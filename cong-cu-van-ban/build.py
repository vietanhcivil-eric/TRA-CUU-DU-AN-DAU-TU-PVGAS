import json,glob,gzip,base64,os,shutil
t=open('tpl.html',encoding='utf8').read();d=open('tam/data.js',encoding='utf8').read()
TV=json.load(open('toan-van.json',encoding='utf8'))
shutil.rmtree('pub',ignore_errors=True);os.makedirs('pub/vb');os.makedirs('out',exist_ok=True);shutil.copytree('tep','pub/tep')
B={v[0]:base64.b64encode(open('vb/'+v[0]+'.json.gz','rb').read()).decode() for v in TV.values()}
goi=[];cur='';n=0;PK={}
for sl,x in B.items():
    if cur and len(cur)+len(x)>620000: goi.append(cur);cur=''
    PK[sl]=len(goi)+1;cur+=sl+' '+x+'\n'
goi.append(cur)
for i,x in enumerate(goi): open(f'pub/vb/goi-{i+1}.txt','w').write(x)
t=t.replace('<!--TACVU-->',open('tac-vu.txt').read().strip())
ng,gio=open('ngay.txt').read().split()
t=t.replace('<!--NGAY-->','/'.join(ng.split('-')[::-1])+', lúc '+gio)
tv='const TV='+json.dumps(TV,ensure_ascii=False,separators=(',',':'))+';const PK='+json.dumps(PK,separators=(',',':'))+';'
h=t.replace('/*DATA*/',d).replace('/*TV*/',tv)
open('pub/index.html','w',encoding='utf8').write(h.replace('<!--EMBED-->',''))
p='out/Tra_cuu_van_ban_phap_luat_du_an_khi.html'
open(p,'w',encoding='utf8').write(h.replace('<!--EMBED-->',''.join(f'<script type="application/json" id="g-{k}">{x}</script>\n' for k,x in B.items())))
print(len(goi),'gói',[len(x)//1024 for x in goi],'tệp độc lập',os.path.getsize(p)//1024,'KB')
