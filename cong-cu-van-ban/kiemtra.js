// mở trang vừa dựng, nạp toàn bộ toàn văn, so với danh mục; sai thì thoát mã 1
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const R=path.join(__dirname,'pub'),sv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':/html$/.test(f)?'text/html; charset=utf-8':'text/plain; charset=utf-8'});r.end(e?'':d)})}).listen(8799);
const b=await chromium.launch(),L=[];
for(const [ten,url] of [['trang',"http://localhost:8799/"],['tệp độc lập','file://'+path.join(__dirname,'out/Tra_cuu_van_ban_phap_luat_du_an_khi.html')]]){
 const p=await b.newPage({viewport:{width:1280,height:900}});p.on('pageerror',e=>L.push(ten+': '+e.message));await p.exposeFunction('__coTep',n=>fs.existsSync(path.join(R,'tep',n)));await p.goto(url);await p.waitForFunction("window.__t");
 const k=await p.evaluate(async()=>{const {VB,M,TV,lay}=window.__t,x=[];let n=0;for(const so of Object.keys(TV)){if(!M.has(so)){x.push(so+' không có trong danh mục');continue}try{const D=await lay(so);n++;const d=D.P.filter(p=>p.k==='d').length;if(d!==TV[so][1])x.push(so+' '+d+' Điều, ghi '+TV[so][1]);if(TV[so][5]&&!await window.__coTep(TV[so][5][1].split('/').pop()))x.push(so+' thiếu tệp biểu mẫu');if(D.P.length<2)x.push(so+' rỗng')}catch(e){x.push(so+' '+e.message)}}
  const ld=VB.filter(v=>!v.so||!v.ten||!v.lv.length||!v.nguon||(v.nguon[1]&&!/^https?:/.test(v.nguon[1]))).map(v=>v.so);return{vb:VB.length,tv:n,x,ld,chan:!!document.querySelector('footer')?.textContent.trim(),ngay:document.body.innerText.match(/cập nhật ngày ([\d\/]+)/)?.[1]}});
 console.log(ten,JSON.stringify(k));if(k.x.length||k.ld.length||!k.chan)L.push(ten);await p.close()}
await b.close();sv.close();if(L.length){console.log('LỖI',L);process.exit(1)}console.log('đạt')})();
