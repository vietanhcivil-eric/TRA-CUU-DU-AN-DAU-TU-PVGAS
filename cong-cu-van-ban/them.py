#!/usr/bin/env python3
"""Thêm văn bản mới: python3 them.py moi.json
moi.json là danh sách bản ghi {so,loai,ten,bh,hl,lv,cq,gc,nguon:[tên,địa chỉ],thay,sua,bo}.
Quan hệ thay thế, sửa đổi, bãi bỏ với văn bản đã có trong danh mục KHÔNG áp dụng ngay mà ghi vào cho-duyet.json."""
import json,sys,re,datetime as dt
from urllib.parse import urlparse
HANG=["Bộ luật","Luật","Nghị quyết","Nghị định","Quyết định","Thông tư","Văn bản hợp nhất"]
f=open('danh-muc.json',encoding='utf8').read();d=json.loads(f);co={v['so'] for v in d['vb']};da=set(json.load(open('da-bo.json',encoding='utf8'))['so']);LV={x[0] for x in d['lv']}
cd=json.load(open('cho-duyet.json',encoding='utf8'));nay=(dt.datetime.now(dt.timezone.utc)+dt.timedelta(hours=7)).date().isoformat()
def quan(u):
    p=urlparse(u);h=p.hostname or '';return p.scheme=='https' and any(h==x or h.endswith('.'+x) for x in ('gov.vn','chinhphu.vn','vbpl.vn','quochoi.vn'))
them=[];loi=[]
for v in json.load(open(sys.argv[1],encoding='utf8')):
    so=v.get('so','');L=[]
    if so in co: L.append('đã có trong danh mục')
    if so in da: L.append('đã được bỏ theo yêu cầu của chủ trang, không thêm lại')
    if not re.fullmatch(r'[\d.]+(/\d{4})?/[A-ZĐ0-9-]+(-[A-ZĐ0-9]+)*',so): L.append('số hiệu sai dạng')
    if v.get('loai') not in HANG: L.append('loại văn bản')
    if len(v.get('ten',''))<8: L.append('tên văn bản')
    for k in ('bh','hl'):
        x=v.get(k)
        if x is None and k=='hl': continue
        try: dt.date.fromisoformat(x)
        except Exception: L.append('ngày '+k)
    if not v.get('lv') or set(v['lv'])-LV: L.append('lĩnh vực')
    n=v.get('nguon') or ['','']
    if len(n)!=2 or not n[0] or not quan(n[1]): L.append('nguồn phải là trang của cơ quan Nhà nước')
    if re.search('[\u2014\\[\\]<>]',json.dumps([v.get('ten'),v.get('gc'),v.get('cq')],ensure_ascii=False)[1:-1]): L.append('ký tự cấm')
    if L: loi.append((so,L));continue
    r={k:v[k] for k in ('so','loai','ten','bh','hl','cq') if k in v};r.setdefault('hl',None);g=(v.get('gc') or '').strip();cau=[]
    for k,t in (('thay','thay thế'),('sua','sửa đổi, bổ sung'),('bo','bãi bỏ')):
        a=v.get(k) or [];cu=[x for x in a if x in co];ng=[x for x in a if x not in co]
        if ng: r[k]=ng
        if cu: cd.append({'moi':so,'quanhe':k,'cu':cu,'ngay':nay});cau.append(t+' '+', '.join(cu))
    if cau: g=(g+' Có nội dung '+'; '.join(cau)+' (chờ đối chiếu, chưa đổi tình trạng văn bản cũ).').strip()
    r.update(lv=v['lv'],kc=1,gc=g,nguon=n,moi=nay);them.append(r);co.add(so)
if loi:
    print('KHÔNG THÊM:');[print(' -',a,b) for a,b in loi]
if them:
    d['vb']=them+d['vb']
    json_=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    open('danh-muc.json','w',encoding='utf8').write('{"lv":'+json_(d['lv'])+',"vb":[\n'+',\n'.join(map(json_,d['vb']))+'\n]}')
    json.dump(cd,open('cho-duyet.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print('Đã thêm',len(them),[x['so'] for x in them]);sys.exit(1 if loi else 0)
