#!/usr/bin/env python3
"""Chỉ chạy khi chủ trang đã duyệt: python3 duyet.py "SỐ HIỆU" ...
Gỡ nhãn "Mới", áp dụng quan hệ thay thế, sửa đổi, bãi bỏ đang chờ của văn bản đó."""
import json,sys,re
d=json.load(open('danh-muc.json',encoding='utf8'));M={v['so']:v for v in d['vb']};cd=json.load(open('cho-duyet.json',encoding='utf8'))
for so in sys.argv[1:]:
    v=M[so];v.pop('moi',None);v['gc']=re.sub(r'\s*Có nội dung [^()]*\(chờ đối chiếu, chưa đổi tình trạng văn bản cũ\)\.','',v['gc']).strip()
    for x in [x for x in cd if x['moi']==so]: v[x['quanhe']]=v.get(x['quanhe'],[])+x['cu'];cd.remove(x)
    print('Đã duyệt',so)
j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
open('danh-muc.json','w',encoding='utf8').write('{"lv":'+j(d['lv'])+',"vb":[\n'+',\n'.join(map(j,d['vb']))+'\n]}');json.dump(cd,open('cho-duyet.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
