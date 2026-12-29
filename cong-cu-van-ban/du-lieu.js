// đọc danh-muc.json, kiểm tra tính nhất quán, ghi tam/data.js cho trang và Excel
const fs=require("fs"),{lv,vb}=JSON.parse(fs.readFileSync("danh-muc.json","utf8")),tv=JSON.parse(fs.readFileSync("toan-van.json","utf8"));
const L=[],S=new Set(),LV=new Set(lv.map(x=>x[0])),HANG=["Bộ luật","Luật","Nghị quyết","Nghị định","Quyết định","Thông tư","Văn bản hợp nhất","Dự thảo"];
for(const v of vb){if(S.has(v.so))L.push("trùng "+v.so);S.add(v.so);if(!HANG.includes(v.loai))L.push(v.so+" loại "+v.loai);if(!v.lv?.length||v.lv.some(x=>!LV.has(x)))L.push(v.so+" lĩnh vực");if(!v.nguon?.[0])L.push(v.so+" thiếu nguồn");if(/[\u2014\[\]]/.test(v.ten+(v.gc||"")))L.push(v.so+" ký tự cấm");for(const k of["bh","hl","hh","moi"])if(v[k]&&!/^\d{4}-\d\d-\d\d$/.test(v[k]))L.push(v.so+" sai ngày "+k)}
for(const k in tv)if(!S.has(k))L.push("toàn văn không có trong danh mục: "+k);
if(L.length){console.log("LỖI",L);process.exit(1)}
fs.mkdirSync("tam",{recursive:true});fs.writeFileSync("tam/data.js","const LV = "+JSON.stringify(lv)+";\nconst VB = [\n"+vb.map(v=>JSON.stringify(v)).join(",\n")+"\n];\n");console.log(vb.length,"văn bản,",Object.keys(tv).length,"toàn văn");
