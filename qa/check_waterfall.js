const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const script=fs.readFileSync(require('path').join(__dirname,'../index.html'),'utf8').split('<script>')[1].split('</script>')[0];
const start=script.indexOf('const F='),end=script.indexOf('const money=');
const ctx=vm.createContext({});vm.runInContext(script.slice(start,end),ctx);
const vectors=[];for(let i=0;i<=120;i++){const exit=BigInt(i)*50000000n;for(const multiple of [1,2]){const out=vm.runInContext(`waterfall(${exit}n,${multiple})`,ctx);vectors.push({exit:String(exit),multiple,status:out.status,cents:out.cents&&Object.fromEntries(Object.entries(out.cents).map(([k,v])=>[k,String(v)])),elections:out.elections,exact:out.exact&&Object.fromEntries(Object.entries(out.exact).map(([k,v])=>[k,[String(v.n),String(v.d)]]))})}}
// Odd cent cases independently check deterministic fractional allocations.
for(const exit of [1n,299999999n,300000001n,599999999n,600000001n,700000001n,1000000001n,3300000001n,4400000001n,5999999999n])for(const multiple of [1,2]){const out=vm.runInContext(`waterfall(${exit}n,${multiple})`,ctx);vectors.push({exit:String(exit),multiple,status:out.status,cents:out.cents&&Object.fromEntries(Object.entries(out.cents).map(([k,v])=>[k,String(v)])),elections:out.elections,exact:out.exact&&Object.fromEntries(Object.entries(out.exact).map(([k,v])=>[k,[String(v.n),String(v.d)]]))})}
assert.throws(()=>vm.runInContext('waterfall(-1n,1)',ctx));assert.throws(()=>vm.runInContext('waterfall(1n,3)',ctx));process.stdout.write(JSON.stringify(vectors));
