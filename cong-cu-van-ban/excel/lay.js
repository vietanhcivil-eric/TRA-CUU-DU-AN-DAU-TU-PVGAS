const fs=require('fs');const {VB,LV,TV}=new Function(fs.readFileSync('../tam/data.js','utf8')+';return{VB,LV}')();
const tv=JSON.parse(fs.readFileSync('../toan-van.json','utf8'));const today=fs.readFileSync('../ngay.txt','utf8').split(' ')[0];const M=new Map(VB.map(v=>[v.so,v]));
for(const v of VB){v.bi=[];v.duoc=[]}
for(const v of VB){for(const s of v.thay||[])M.get(s)?.bi.push(v);for(const s of v.bo||[]){const t=M.get(s);if(t){t.bi.push(v);t.bb=1}}for(const s of v.sua||[])M.get(s)?.duoc.push(v)}
for(const v of VB)v.het=[v.hh,...v.bi.map(b=>b.hl)].filter(Boolean).sort()[0]||null;
const TT={con:"Còn hiệu lực",sua:"Còn hiệu lực, đã sửa đổi",chua:"Chưa có hiệu lực",het:"Hết hiệu lực",xm:"Chưa xác minh",hn:"Bản hợp nhất",dt:"Dự thảo"};
const tinh=(v,D)=>{if(v.loai==="Dự thảo")return"dt";if(v.loai==="Văn bản hợp nhất")return"hn";if(v.het&&D>=v.het)return"het";if((v.bh&&D<v.bh)||(v.hl&&D<v.hl))return"chua";if(!v.hl&&v.st!=="con")return v.st||"xm";return v.duoc.some(x=>x.hl?x.hl<=D:x.st==="con")||(v.suaboi||[]).length||v.mp?"sua":"con"};
const LN=Object.fromEntries(LV);
const dem=so=>{if(!tv[so])return null;const k=JSON.parse(require('zlib').gunzipSync(fs.readFileSync('../vb/'+tv[so][0]+'.json.gz'))).k;return [k.filter(x=>x[0]==='d').length,k.filter(x=>x[0]==='l').length,k.filter(x=>x[0]==='u').length]};
fs.writeFileSync('../tam/vb.json',JSON.stringify(VB.map(v=>{const t=tinh(v,today);return{so:v.so,loai:v.loai,ten:v.ten,bh:v.bh||null,hl:v.hl||null,het:v.het,tt:t==='sua'&&v.mp?'Hết hiệu lực một phần':TT[t],bi:v.bi.map(x=>x.so),bb:v.bb||0,sua:[...new Set([...v.duoc.filter(x=>x.hl?x.hl<=today:x.st==="con").map(x=>x.so),...(v.suaboi||[])])],hn:v.hn||'',lv:v.lv.map(l=>LN[l]).join('; '),gc:v.gc||'',ng:v.nguon,moi:v.moi||'',dem:dem(v.so)}})));
const n={};JSON.parse(fs.readFileSync('../tam/vb.json')).forEach(x=>n[x.tt]=(n[x.tt]||0)+1);console.log(n);
