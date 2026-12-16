// Ejecutar con node pruebas/calculadora.cjs desde cualquier carpeta.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const path = require("node:path");
const vm = require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../herramientas/calculadora.html"),"utf8");
const script=html.match(/<script>([\s\S]+?)<\/script>/)[1];
const nodes={};
function get(id){
  return nodes[id]??={value:"",get valueAsNumber(){return this.value===""?NaN:Number(this.value)},addEventListener(name,fn){this[name]=fn}};
}
let csvFile;
const scope={document:{getElementById:get,createElement(){return {click(){}}}},window:{print(){}},Blob,URL:{createObjectURL(b){csvFile=b;return "blob:"},revokeObjectURL(){}},setTimeout:f=>f()};
vm.runInNewContext(script+"\nthis.api={calculate,scenario,fields};",scope);
const {calculate,scenario,fields}=scope.api;
const d=Object.fromEntries(fields.map(([k,,v])=>[k,v]));
function approx(actual,expected){assert.ok(Math.abs(actual-expected)<0.00001,actual+" vs "+expected)}
const [a,b]=scenario(d);
assert.equal(a.cash,730);
assert.equal(a.cost,650);
assert.equal(a.n,95);
approx(a.unitUSD,650/95);
approx(a.gain,193500/95);
approx(a.margin,11.31578947);
approx(a.total,193500);
approx(a.minprice,17684.2105263);
approx(a.maxads,1586.842105);
assert.equal(a.maxcost,10500);
approx(b.gain,-331.666666667);
approx(b.margin,-1.84259259);
assert.equal(b.cost,689);
assert.equal(b.n,90);
approx(scenario({...d,fxup:0})[1].gain,816.6666667);
approx(scenario({...d,fxup:0,more:0})[1].gain,1421.052632);
approx(scenario({...d,fxup:0,up:0})[1].gain,1466.666667);
assert.equal(calculate({...d,credit:0}).cost,730);
assert.deepEqual(...scenario({...d,up:0,more:0,fxup:0}));
for(const edit of [{qty:0},{loss:100},{more:95},{qty:3.3},{credit:161},{price:0},{fx:0},{rate:90},{ship:-1},{vars:NaN},{unit:Infinity}])assert.throws(()=>scenario({...d,...edit}));
get("sample").onclick();
assert.match(get("metrics").innerHTML,/11,32/);
assert.match(get("rows").innerHTML,/−?331,67/);
assert.equal(get("csv").disabled,false);
get("csv").onclick();
get("clear").onclick();
assert.equal(get("csv").disabled,true);
assert.equal(get("rows").textContent,"");
get("sample").onclick();get("loss").value=100;get("inputs").input();
assert.match(get("err").textContent,/vendible/);
csvFile.text().then(t=>{assert.match(t,/Caja al recibir \(USD\);730;769/);console.log("OK · ejemplo, escenarios, límites, edición y exportación CSV")});
