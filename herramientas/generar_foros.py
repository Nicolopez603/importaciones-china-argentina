"""Regenera las cinco lecturas y el buscador desde el registro revisado. Python 3.9+."""
import html
import json
import re
from pathlib import Path
from urllib.parse import urlparse

BASE = Path(__file__).resolve().parents[1]
datos = json.loads((BASE/'foros/evidencia.json').read_text(encoding='utf-8'))
fecha, temas, fichas = (datos[k] for k in ('revision', 'temas', 'fichas'))
assert len(fichas) == len({item['id'] for item in fichas})
urls = [url for item in fichas for url in item['links']]
assert len(urls) == len(set(urls)), "Enlace repetido. Agrupá las referencias al mismo caso."
for item in fichas:
    assert item['tema'] in temas and re.fullmatch(r'[A-Z]\d{2,}', item['id'])
    assert item['links'] and all(urlparse(u).scheme == 'https' for u in item['links'])
    assert all(item.values())

for clave, (titulo, destino, breve, objetivo) in temas.items():
    assert re.fullmatch('[a-z-]+',clave)
    lote = [f for f in fichas if f['tema']==clave]
    secciones = [
        f"# {titulo}",
        f"{objetivo} [Guía práctica](../{destino}) · [Cruce entre fuentes](contradicciones.md) · [Todas las comunidades](README.md)",
        "Cada ficha distingue lo que cuenta la fuente de la acción sugerida. La fecha corresponde al hilo o publicación identificable. Los comentarios pueden ser posteriores. Los relatos no fueron auditados.",
    ]
    for f in lote:
        enlaces = ' · '.join(f"[{f['red'] if i==0 else 'Publicación vinculada'}]({url})" for i,url in enumerate(f['links']))
        secciones.extend([
            f"## {f['id']} · {f['titulo']}",
            f"{enlaces} · {f['fecha']} · **{f['tipo']}**",
            f['observacion'],
            f"**Para tu compra**  \n{f['accion']}",
            f"**Alcance**  \n{f['limite']}"
        ])
    secciones.append(f'---\n\n[Inicio](../README.md) · [Índice](../INDEX.md) · [Método](../fuentes/metodo.md) · Revisión {fecha}')
    (BASE/'foros'/f'{clave}.md').write_text('\n\n'.join(secciones)+'\n',encoding='utf-8')

plantilla = r"""<!doctype html>
<html lang="es-AR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Casos y preguntas · China a Argentina</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f5f0;color:#142e39;font:16px/1.55 system-ui,sans-serif}
main{max-width:1170px;margin:auto;padding:32px 22px}header{padding:26px;border-radius:14px;background:#102f3b;color:#fff}
h1,h2{margin:0;line-height:1.2;letter-spacing:-.03em}h1{font-size:clamp(1.8rem,4vw,2.65rem)}h2{font-size:1.24rem}
header span{display:block;margin-bottom:12px;color:#9bdbcb;font-size:.78rem;font-weight:700;letter-spacing:.13em}
header p{max-width:72ch;margin-bottom:0}label{font-size:.81rem;font-weight:650;display:block;min-width:0}
nav{display:grid;grid-template-columns:1.55fr repeat(4,1fr);gap:12px;align-items:end;padding:18px 0 10px}
select,input,button{font:inherit;font-size:.94rem;color:inherit;border:1px solid #b9cdc9;border-radius:7px;background:white;padding:11px}
select,input{display:block;width:100%;margin-top:5px;font-weight:450;height:46px}button{cursor:pointer;padding:7px 13px}
input:focus,button:focus-visible,select:focus{outline:3px solid #d29428;outline-offset:1px}
.line{display:flex;align-items:center;justify-content:space-between;margin:8px 0 16px;gap:12px}
#cards{display:grid;grid-template-columns:1fr 1fr;gap:16px}
article{border:1px solid #d7e2dd;border-radius:12px;padding:20px;background:white;display:flex;flex-direction:column;overflow-wrap:anywhere}
.tag{font-size:.78rem;font-weight:730;display:block;color:#176750;margin-bottom:11px;letter-spacing:.04em}
.meta{color:#536872;font-size:.84rem;margin-top:8px}article p{margin:12px 0}
.do{border-left:3px solid #438b77;background:#f0f7f5;padding:13px;margin:0}.limit{color:#4f6267;font-size:.9rem}
.links{margin-top:auto;padding-top:7px}a{color:#12634e;font-weight:650;text-underline-offset:.23em}footer{margin-top:18px;font-size:.86rem}
@media(max-width:930px){nav{grid-template-columns:1fr 1fr}label:first-child{grid-column:span 2}}
@media(max-width:740px){#cards{grid-template-columns:1fr}header,article{padding:17px}main{padding:15px 12px}}
@media print{nav,button{display:none}#cards{display:block}article{break-inside:avoid;margin:8px}header{background:white;color:black}}
</style>
<main>
<header><span>CHINA → ARGENTINA &nbsp; / &nbsp; COMUNIDADES</span>
<h1>¿A quién le pasó algo parecido?</h1>
<p>Buscá un problema y compará lo que cuentan compradores, vendedores y operadores. Hay preguntas abiertas y experiencias sin verificar. Confirmá las reglas con el organismo competente.</p></header>
<nav aria-label="Buscar y filtrar">
<label>Buscar<input type="search" id="q" placeholder="Ej. flete, 1688, cupo"></label>
<label>Ámbito<select id="zona"></select></label>
<label>Tema<select id="tema"></select></label>
<label>Comunidad<select id="red"></select></label>
<label>Tipo de fuente<select id="tipo"></select></label>
</nav>
<div class="line"><b id="count" role="status"></b><button id="reset">Limpiar filtros</button></div>
<div id="cards"></div>
<footer>Consulta del __FECHA__. El buscador funciona sin conexión. Para abrir las fuentes originales necesitás internet y, en algunos sitios, una cuenta.</footer>
</main>
<script type="application/json" id="dataset">__JSON__</script>
<script>
const byId=id=>document.getElementById(id);
const {temas,fichas}=JSON.parse(byId("dataset").textContent);
const dims=["zona","tema","red","tipo"];
const clean=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
const names=d=>[...new Set(fichas.map(f=>f[d]))].sort((a,b)=>a.localeCompare(b,"es"));
for(const d of dims){
  byId(d).add(new Option("Mostrar todo",""));
  for(const val of names(d))byId(d).add(new Option(d==="tema"?temas[val][2]:val,val));
  byId(d).onchange=render;
}
function filterRecords(query,filters){
  const words=clean(query.trim()).split(/\s+/);
  return fichas.filter(f=>{
    if(!dims.every(k=>!filters[k]||filters[k]===f[k]))return false;
    const doc=clean([...Object.values(f),temas[f.tema][0]].join(" "));
    return words.every(w=>doc.includes(w));
  });
}
function render(){
  const out=filterRecords(byId("q").value,Object.fromEntries(dims.map(d=>[d,byId(d).value])));
  byId("count").textContent=out.length?out.length+" de "+fichas.length+" fichas":"Sin coincidencias. Probá con menos filtros.";
  const grid=byId("cards");grid.replaceChildren();
  for(const f of out){
    const card=document.createElement("article");
    const line=(tag,content,cl="")=>{const el=document.createElement(tag);el.className=cl;el.textContent=content;card.append(el);return el};
    line("span",f.id+" · "+temas[f.tema][2]+" · "+f.zona,"tag");
    line("h2",f.titulo);
    line("span",f.red+" · "+f.fecha+" · "+f.tipo,"meta");
    line("p",f.observacion);line("p",f.accion,"do");line("p",f.limite,"limit");
    const links=line("div","","links");
    f.links.forEach((url,i)=>{
      const a=document.createElement("a");a.href=url;a.rel="noopener noreferrer";a.target="_blank";a.textContent=i?"Publicación vinculada ↗":"Abrir fuente ↗";
      if(i)links.append("  ·  ");links.append(a);
    });
    grid.append(card);
  }
}
byId("reset").onclick=()=>{for(const d of [...dims,"q"])byId(d).value="";render()};
byId("q").oninput=render;
render();
</script></html>"""
contenido = json.dumps(datos,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
resultado = plantilla.replace('__FECHA__',html.escape(fecha)).replace('__JSON__',contenido)
(BASE/'herramientas/buscar-foros.html').write_text(resultado,encoding='utf-8')
print(f"{len(fichas)} fichas, {len(urls)} publicaciones y {len(temas)} guías.")
