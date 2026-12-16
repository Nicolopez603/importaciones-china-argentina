"""Comprueba la navegación, el índice de casos y las tablas. Sin red."""
from pathlib import Path
from urllib.parse import urlparse, unquote
import csv, json, re

base=Path(__file__).resolve().parents[1]
files={p for p in base.rglob("*") if p.is_file() and not any(t.startswith(".") or t in {"__pycache__","privado","operaciones-reales"} for t in p.relative_to(base).parts)}
links={}
external=set()
n=0
for p in files:
    if p.suffix==".md":
        text=p.read_text(encoding="utf-8")
        assert text.startswith("# ") and "@{" not in text,p
        links[p]=set()
        for href in re.findall(r'\]\(([^)\n]+)\)',text):
            url=urlparse(href)
            if url.scheme:
                assert url.scheme=="https" and url.netloc and not re.search(r"\s",href),href
                external.add(href)
            else:
                local=(p.parent/unquote(url.path)).resolve()
                assert local in files,(p,href)
                links[p].add(local)
                n+=1
        previous=None
        for line in text.splitlines():
            if line.startswith("|"):
                assert line.endswith("|"),(p,line)
                width=line.count("|")
                if previous:assert width==previous,(p,line)
                previous=width
            else: previous=None
    if p.suffix==".csv":
        rows=list(csv.reader(p.read_text(encoding="utf-8").splitlines(),delimiter=";"))
        assert len(rows)>1 and all(len(row)==len(rows[0]) for row in rows),p
seen=set()
todo=[base/"README.md"]
while todo:
    p=todo.pop()
    if p in seen:continue
    seen.add(p)
    todo.extend(links.get(p,set())-seen)
assert not files-seen,files-seen
data=json.loads((base/"foros/evidencia.json").read_text(encoding="utf-8"))
entries=data["fichas"]
assert len(entries)==len({f["id"] for f in entries})
sources=set()
for f in entries:
    page=(base/"foros"/(f['tema']+".md")).read_text(encoding='utf-8')
    assert '## '+f['id']+' · '+f['titulo'] in page
    for key in ('observacion','accion','limite'):assert f[key] in page
    for url in f['links']:
        assert url in page and url not in sources,url
        sources.add(url)
index=(base/'foros/README.md').read_text(encoding="utf-8")
assert f"{len(entries)} fichas" in index and f"{len(sources)} publicaciones" in index
for f in entries:assert f['id'] in index
print(f"OK · {len(seen)} archivos alcanzables, {len(links)} Markdown, {n} enlaces internos y {len(external)} URL externas distintas.")
print(f"OK · {len(entries)} fichas y {len(sources)} referencias de comunidad.")
