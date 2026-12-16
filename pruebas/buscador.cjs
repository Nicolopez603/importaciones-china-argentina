const fs=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");
const assert=require("node:assert/strict");
const file=fs.readFileSync(path.join(__dirname,"../herramientas/buscar-foros.html"),"utf8");
const raw=file.match(/id="dataset">([\s\S]+?)<\/script>/)[1];
const data=JSON.parse(raw);
const official=JSON.parse(fs.readFileSync(path.join(__dirname,"../foros/evidencia.json"),"utf8"));
assert.deepEqual(data,official);
const script=file.match(/<script>([\s\S]+?)<\/script>/)[1];
function node(){return {textContent:"",value:"",items:[],append(x){this.items.push(x)},replaceChildren(){this.items=[]},add(x){this.items.push(x)}}}
const values={};
const get=k=>values[k]??=node();
get("dataset").textContent=raw;
const scope={document:{getElementById:get,createElement:node},Option:function(title,value){this.title=title;this.value=value}};
vm.runInNewContext(script+"\nthis.search=filterRecords;",scope);
assert.equal(get("cards").items.length,data.fichas.length);
for(const dim of ["zona","red","tema","tipo"]){
  for(const val of new Set(data.fichas.map(f=>f[dim]))){
    const expected=data.fichas.filter(f=>f[dim]===val).length;
    assert.equal(scope.search("",{[dim]:val}).length,expected);
  }
}
assert.equal(scope.search("P04",{}).length,1);
assert.equal(scope.search("oCa codigo",{zona:"Argentina",red:"r/AskArgentina"})[0].id,"P05");
assert.equal(scope.search("reinspeccion",{tema:"calidad"})[0].id,"Q01");
assert.equal(scope.search("Flete",{}).length>1,true);
get("q").value="xyz_inexistente";get("q").oninput();
assert.equal(get("cards").items.length,0);
get("reset").onclick();
assert.equal(get("cards").items.length,data.fichas.length);
console.log("OK · fichas, cinco temas, texto, acentos y filtros combinados");
