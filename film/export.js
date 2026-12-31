// Dumps the house model out of ../index.html (geometry data, material table, textures, leaf cards, terrain) for scene.py.
// usage: node export.js <outdir>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
(async()=>{
 const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8').replace('window.__mph={',()=>'window.__x={DATA,MD,TEXC,GROUPS,MESH,terrain,leafTex,Z0,hgt};window.__mph={');
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:320,height:200}});
 await p.route('**/*',r=>r.request().url()==='http://film.local/'?r.fulfill({contentType:'text/html',body:html}):r.abort());
 await p.goto('http://film.local/',{waitUntil:'commit'});await p.waitForFunction('window.__x',{timeout:60000});
 const r=await p.evaluate(()=>{const X=window.__x,o={DATA:X.DATA,MD:X.MD,Z0:X.Z0,tex:{},leaves:[],other:[]};
  for(const k in X.TEXC)o.tex[k]=X.TEXC[k].image.toDataURL('image/png');o.tex.leaf=X.leafTex.image.toDataURL('image/png');
  o.tex.terrain=X.terrain.material.map.image.toDataURL('image/jpeg',.93);
  const g=X.terrain.geometry.attributes;o.terrain={P:Array.from(g.position.array),U:Array.from(g.uv.array)};
  for(const m of X.MESH)if(m.geometry.attributes.color&&m.material.map)o.leaves.push({g:m.userData.g,cls:m.userData.cls,P:Array.from(m.geometry.attributes.position.array),U:Array.from(m.geometry.attributes.uv.array),C:Array.from(m.geometry.attributes.color.array)});
  return o});
 for(const k in r.tex){fs.writeFileSync(path.join(out,k+(k==='terrain'?'.jpg':'.png')),Buffer.from(r.tex[k].split(',')[1],'base64'))}
 delete r.tex;fs.writeFileSync(path.join(out,'model.json'),JSON.stringify(r));console.log(r.leaves.map(l=>[l.g,l.cls,l.P.length/18]),r.terrain.P.length/9,r.DATA.site.bounds);await b.close()})();
