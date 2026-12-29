import json,sys,datetime as dt,math,re
from url import *; from canhbao import CB,DD
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter as L
V={v['so']:v for v in json.load(open('../tam/vb.json'))}
D=lambda s:dt.date.fromisoformat(s) if s else None
F='Times New Roman'
A,B,C,G='Bổ sung phụ lục, biểu mẫu','Ghi nhận phần hết hiệu lực','Đối chiếu tệp Word, chưa có phụ lục','Văn bản mới đưa vào danh mục'
S='Văn bản sửa đổi, đính chính dùng làm căn cứ'
W='Bổ sung phụ lục, biểu mẫu theo tệp Word trên vbpl.vn; đối chiếu nội dung các Điều.'
NGAY=open('../ngay.txt').read().split()[0];NV='/'.join(NGAY.split('-')[::-1])
N=[
('44/2026/TT-BTC',G,'Đưa vào danh mục kèm toàn văn, 19 mẫu báo cáo, 27 phụ biểu.','Thay thế Thông tư 05/2023/TT-BKHĐT từ 22/4/2026. Dự án theo Luật Đầu tư dùng Mẫu số 13, báo cáo hằng quý và cả năm trên Hệ thống của Bộ Tài chính.'),
('363/QĐ-BCT',G,'Đưa vào danh mục kèm toàn văn, 3 phụ lục, 16 bảng; đối chiếu bản ký trên Cổng TTĐT Bộ Công Thương.','Thay thế về nội dung Quyết định 893/QĐ-TTg (chấm dứt hiệu lực từ 28/02/2026 theo Quyết định 738/QĐ-TTg). Kho LNG, đường ống khí: Phụ lục I, Bảng 5 đến Bảng 9.'),
('768/QĐ-TTg',G,'Đưa vào danh mục kèm toàn văn, các phụ lục và 39 bảng; đối chiếu Công báo, sửa lỗi gõ chữ.','Đang được điều chỉnh theo trình tự rút gọn, theo dõi quyết định mới. Công suất 3 dự án điện gió Quảng Trị trên Công báo khác bản ký, dùng theo bản ký.'),
('861/QĐ-TTg',G,'Đưa vào danh mục kèm toàn văn, 12 phụ lục; đối chiếu Công báo.','Đã được điều chỉnh bởi Quyết định 2579/QĐ-BCT ngày 08/10/2026 về dầu thô, xăng dầu; phải đọc cùng khi viện dẫn.'),
('13/2011/NĐ-CP',A,'Bổ sung Phụ lục I, II, III theo tệp Word trên vbpl.vn; đối chiếu nội dung các Điều.','Phụ lục I, II, III đã bị thay thế toàn bộ bởi Nghị định 25/2019/NĐ-CP từ 22/4/2019; Điều 3, Điều 7 đã bãi bỏ. Tra khoảng cách an toàn tại Nghị định 25/2019/NĐ-CP.'),
('87/2018/NĐ-CP',A,W,'Đã được sửa đổi bởi Nghị định 17/2020/NĐ-CP.'),
('45/2023/NĐ-CP',A,'Bổ sung phụ lục, trong đó có hợp đồng chia sản phẩm dầu khí mẫu (Phụ lục B); đối chiếu nội dung các Điều.','Theo dõi nghị định hướng dẫn Luật Dầu khí 2026 thay thế văn bản này.'),
('25/2026/NĐ-CP',A,W,'Kế hoạch, biện pháp phòng ngừa, ứng phó sự cố hóa chất.'),
('01/2026/TT-BCT',A,'Bổ sung 19 phụ lục, 25 mẫu theo tệp nén trên vbpl.vn (tệp mang tên bản rà soát ban hành).','Phụ lục IX và các Mẫu 06a, 06b, 06c, 10a, 10b, 10c, 11a, 11b, 11c đã bị thay thế bởi Thông tư 26/2026/TT-BCT từ 29/5/2026. Khi dùng chính thức cần đối chiếu bản ký.'),
('36/2026/TT-BXD',A,'Bổ sung 8 phụ lục, 10 mẫu theo tệp PDF trên vbpl.vn; ghi chú 11 chỗ đính chính.','Được đính chính bởi Quyết định 1538/QĐ-BXD ngày 28/8/2026 (Điều 4, Điều 11, Phụ lục I, II, III). Nên tra cùng bản hợp nhất 89/2026/VBHN-TT-BXD.'),
('210/2026/NĐ-CP',A,W,'Hướng dẫn hợp đồng xây dựng theo Luật Xây dựng 135/2025/QH15.'),
('37/2017/NĐ-CP',A,W,'Điều 6, 10, 11, 12 đã bãi bỏ theo Điều 78 Nghị định 14/2026/NĐ-CP.'),
('101/2024/NĐ-CP',A,W+' Tệp mang tên bản dự thảo trình ký, danh mục biểu mẫu khớp bản trên Cổng TTĐT Chính phủ.','Điều 7, 21, 22, 28 đến 49, 60 và các Mẫu 01/ĐK đến 12/ĐK, 14/ĐK không còn hiệu lực.'),
('112/2024/NĐ-CP',A,W,'Điều 11, 12, 13 hết hiệu lực; Phụ lục I, III đã bị thay thế; Phụ lục II, VII đến XIII đã bãi bỏ.'),
('48/2026/NĐ-CP',A,W,'Sửa đổi Nghị định 08/2022/NĐ-CP; đọc cùng Nghị định 05/2025/NĐ-CP.'),
('09/2026/TT-BNNMT',A,W,'Sửa đổi Thông tư 02/2022/TT-BTNMT. Ngày ban hành, ngày hiệu lực cần đối chiếu trên bản gốc.'),
('53/2024/NĐ-CP',A,W,'Đã được sửa đổi bởi Nghị định 23/2026/NĐ-CP.'),
('91/2024/NĐ-CP',A,W,'Sửa đổi Nghị định 156/2018/NĐ-CP.'),
('102/2024/NĐ-CP',B,'Ghi chú tại 22 Điều và các biểu mẫu không còn hiệu lực.','Điều 20, 21, 23, 32, 33, 34, 44, 45, 48 đến 53, 60, 64, 65, 66, 68, 73, 106, 107 và phần lớn biểu mẫu hết hiệu lực.'),
('71/2024/NĐ-CP',B,'Ghi chú tại các Điều, phụ lục, biểu mẫu không còn hiệu lực.','Điều 11, 16, 17, 24 đến 29, 37 hết hiệu lực từ 31/01/2026. Biểu mẫu dùng Mẫu số 29 đến 42 Phụ lục II Nghị định 151/2025/NĐ-CP.'),
('88/2024/NĐ-CP',B,'Ghi chú tại mẫu quyết định phê duyệt phương án bồi thường, hỗ trợ, tái định cư.','Mẫu tại phụ lục hết hiệu lực; biểu mẫu do Ủy ban nhân dân cấp tỉnh quy định (khoản 1 Điều 15 Nghị định 49/2026/NĐ-CP).'),
('103/2024/NĐ-CP',B,'Ghi chú tại Điều 3, Điều 23 và phần biểu mẫu.','Điều 3, Điều 23 đã bãi bỏ theo khoản 3 Điều 14 Nghị định 50/2026/NĐ-CP. Biểu mẫu đối chiếu Nghị định 291/2025/NĐ-CP trước khi dùng.'),
('151/2025/NĐ-CP',B,'Ghi chú tại các Điều, Phụ lục I, Phụ lục II không còn hiệu lực.','Từ 31/01/2026: Điều 4, 10, 11, 19, 20 hết hiệu lực; Điều 5, Điều 9 chỉ còn một phần; Phụ lục II chỉ còn Mẫu số 14 đến 14đ, 28 đến 43.'),
('226/2025/NĐ-CP',B,'Ghi chú tại Phụ lục IV.','Phụ lục IV hết hiệu lực từ 31/01/2026 (điểm g khoản 3 Điều 16 Nghị định 49/2026/NĐ-CP).'),
('08/2022/NĐ-CP',B,'Đối chiếu nội dung các Điều với tệp Word trên vbpl.vn; ghi chú các Điều đã bãi bỏ.','Điều 28, 29 và Điều 77 đến 88 đã bãi bỏ. vbpl.vn ghi hết hiệu lực toàn bộ từ 09/10/2026 nhưng không nêu văn bản thay thế: phải xác nhận lại trước khi viện dẫn. Phụ lục xem bản hợp nhất 49/VBHN-BNNMT.'),
('05/2025/NĐ-CP',B,'Ghi chú tại phụ lục sửa đổi.','Phụ lục đã sửa đổi tại đây tiếp tục bị thay thế, bãi bỏ theo Điều 35, khoản 2 Điều 36 Nghị định 48/2026/NĐ-CP.'),
('11/2021/NĐ-CP',B,'Ghi chú tại Mẫu số 01, 05, 06, 10, 11.','Mẫu số 01, 05, 06 dùng theo Nghị định 44/2026/NĐ-CP; Mẫu số 10 theo Nghị định 65/2025/NĐ-CP; Mẫu số 11 đã bãi bỏ.'),
('58/2017/NĐ-CP',B,'Đối chiếu nội dung các Điều với tệp Word trên vbpl.vn; ghi chú Điều 99, Điều 100. Chưa có phụ lục, biểu mẫu.','Điều 99, Điều 100 đã bãi bỏ theo khoản 2 Điều 43 Nghị định 14/2026/NĐ-CP. Bản hợp nhất: 120/VBHN-BXD tháng 10/2026.'),
('14/2026/NĐ-CP',B,'Ghi chú tại Điều 22, Điều 24. Chưa có biểu mẫu (vbpl.vn chưa đăng tệp).','Điều 22, Điều 24 không còn hiệu lực từ 01/7/2026.'),
('217/2026/NĐ-CP',B,'Ghi chú tại Điều 74.','Điều 74 đã bãi bỏ theo Điều 39 Nghị định 347/2026/NĐ-CP, từ 15/9/2026. Bản hợp nhất: 91/2026/VBHN-NĐ-BXD.'),
('105/2025/NĐ-CP',B,'Ghi chú tại Điều 10, Phụ lục III, IV, V, VIII.','Từ 15/9/2026: Điều 10, Phụ lục V đã bãi bỏ; Phụ lục III, IV và một số mẫu PC đã bị thay thế bởi Nghị định 347/2026/NĐ-CP.'),
('212/2026/NĐ-CP',C,'Đối chiếu nội dung các Điều với tệp Word trên vbpl.vn.','Tệp Word trên vbpl.vn không kèm phụ lục, biểu mẫu; phải tải bản có phụ lục.'),
('66.19/2026/NQ-CP',C,'Đối chiếu nội dung các Điều với tệp Word trên vbpl.vn.','Áp dụng đến hết 28/02/2027. Nội dung cắt giảm thủ tục nằm ở phụ lục, hiện chỉ có bản PDF; phải tải bản đầy đủ trước khi áp dụng.'),
('26/2026/TT-BCT',G,'Đưa vào danh mục, dẫn chiếu với Thông tư 01/2026/TT-BCT. Chưa có toàn văn trên trang tra cứu.','Điều 24 thay Phụ lục IX và 9 mẫu của Thông tư 01/2026/TT-BCT; Điều 23 sửa đổi Thông tư 02/2026/TT-BCT.'),
('32/VBHN-BCT',G,'Đưa vào danh mục.','Chỉ dùng để tra cứu, khi viện dẫn phải dẫn văn bản gốc. Chưa tìm được trang trên thuvienphapluat.vn, tạm dùng liên kết tìm kiếm.'),
('89/2026/VBHN-TT-BXD',G,'Đưa vào danh mục.','Hợp nhất Thông tư 36/2026/TT-BXD và Quyết định 1538/QĐ-BXD. Chỉ dùng để tra cứu, khi viện dẫn phải dẫn văn bản gốc.'),
('25/2019/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 13/2011/NĐ-CP.','Phụ lục I, II, III là phụ lục đang dùng để xác định khoảng cách an toàn.'),
('49/2026/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 71, 88, 101, 102/2024, 151 và 226/2025.','Khoản 1 Điều 15: trình tự, thủ tục, biểu mẫu đất đai do Ủy ban nhân dân cấp tỉnh quy định.'),
('50/2026/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 103/2024/NĐ-CP.','Trang tra cứu chưa kèm phụ lục (vbpl.vn chỉ có bản PDF); phải tải bản có phụ lục.'),
('291/2025/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 103/2024/NĐ-CP.','Khoản 21 Điều 1 sửa đổi, bổ sung, bãi bỏ một số mẫu.'),
('65/2025/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 11/2021/NĐ-CP.','Đã được sửa đổi bởi Nghị định 44/2026/NĐ-CP; vbpl.vn ghi hết hiệu lực từ 26/01/2026 nhưng Nghị định 44/2026/NĐ-CP không bãi bỏ. Đối chiếu khi áp dụng.'),
('44/2026/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 11/2021/NĐ-CP.','Khoản 2 Điều 45: mẫu thay thế trong hồ sơ giao khu vực biển.'),
('110/2026/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 08/2022/NĐ-CP. Chưa có toàn văn trên trang tra cứu.','Khoản 2 Điều 22 bãi bỏ Chương VI Nghị định 08/2022/NĐ-CP từ 25/5/2026.'),
('347/2026/NĐ-CP',S,'Căn cứ ghi chú tại Nghị định 105/2025/NĐ-CP và Nghị định 217/2026/NĐ-CP.','Hiệu lực từ 15/9/2026; thay đổi thẩm quyền, trình tự kiểm tra và biểu mẫu phòng cháy, chữa cháy.'),
('1538/QĐ-BXD',S,'Căn cứ ghi chú đính chính tại Thông tư 36/2026/TT-BXD.','Nội dung đính chính đã đưa vào bản hợp nhất 89/2026/VBHN-TT-BXD.'),
]
V['1538/QĐ-BXD']=dict(so='1538/QĐ-BXD',loai='Quyết định',ten='Đính chính Thông tư số 36/2026/TT-BXD hướng dẫn một số nội dung, phương pháp xác định và quản lý chi phí đầu tư xây dựng',bh='2026-08-28',hl=None,tt='Văn bản đính chính',ng=['',''],lv='Chi phí, hợp đồng xây dựng',gc='',bi=[],bb=0)
NGOAI={'110/2026/NĐ-CP':'2026-05-25'}   # đã bỏ khỏi danh mục, vẫn là căn cứ bãi bỏ Chương VI NĐ 08/2022: ngày hiệu lực
BO=set(json.load(open('../da-bo.json'))['so']);N=[x for x in N if x[0] not in BO]
MO='Tự động bổ sung, chờ đối chiếu'
N=[(v['so'],MO,'Đưa vào danh mục ngày '+'/'.join(v['moi'].split('-')[::-1])+'. Chưa có toàn văn trên trang tra cứu.',v['gc']) for v in V.values() if v.get('moi')]+N
assert len({x[0] for x in N})==len(N)
# ---- định dạng
wb=Workbook()
xanh='0563C1';vien=Side(style='thin',color='A6A6A6');BD=Border(left=vien,right=vien,top=vien,bottom=vien)
HF=PatternFill('solid',fgColor='1F3864')
def tieude(ws,t,p,n,kt=14):
    ws['A1']=t;ws['A1'].font=Font(name=F,size=kt,bold=True,color='1F3864');ws['A2']=p;ws['A2'].font=Font(name=F,size=11,italic=True,color='404040')
    ws.row_dimensions[1].height=24;ws.row_dimensions[2].height=18
def dau(ws,r,cols):
    for i,(h,w) in enumerate(cols,1):
        c=ws.cell(r,i,h);c.font=Font(name=F,size=11,bold=True,color='FFFFFF');c.fill=HF;c.border=BD;c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True);ws.column_dimensions[L(i)].width=w
    ws.row_dimensions[r].height=34
def o(ws,r,c,v,al='left',link=None,b=False,fmt=None,wrap=True):
    x=ws.cell(r,c,v);x.font=Font(name=F,size=11,bold=b,color=xanh if link else '000000',underline='single' if link else None)
    x.alignment=Alignment(horizontal=al,vertical='top',wrap_text=wrap);x.border=BD
    if link: x.hyperlink=link;x.font=Font(name=F,size=11,bold=b,color=xanh,underline='single')
    if fmt: x.number_format=fmt
    return x
def cao(ws,r,vals,cols):
    n=1
    for v,(h,w) in zip(vals,cols):
        if isinstance(v,str):
            k=sum(max(1,math.ceil(len(p)*.94/(w-1))) for p in v.split('\n'));n=max(n,k)
    ws.row_dimensions[r].height=min(400,n*15+4)
def trang(ws,r,cot,h):
    ws.freeze_panes=ws.cell(h+1,3);ws.auto_filter.ref=f'A{h}:{L(cot)}{r}'
    ws.page_setup.orientation='landscape';ws.page_setup.paperSize=9;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True
    ws.print_title_rows=f'{h}:{h}';ws.page_margins.left=ws.page_margins.right=.4;ws.page_margins.top=.5;ws.page_margins.bottom=.75;ws.page_margins.footer=.35
    ws.oddFooter.center.text='Trang &P/&N';ws.oddFooter.center.size=9;ws.sheet_view.showGridLines=False;ws.sheet_view.zoomScale=100
DF='dd/mm/yyyy'
MAU={'Hết hiệu lực một phần':'FFF2CC','Hết hiệu lực':'F8CBAD','Chưa có hiệu lực':'DDEBF7','Còn hiệu lực, đã sửa đổi':'FFF2CC'}
def to(c,tt):
    if tt in MAU: c.fill=PatternFill('solid',fgColor=MAU[tt])
# ---- 1. Văn bản vừa cập nhật
ws=wb.active;ws.title='Văn bản vừa cập nhật'
tieude(ws,'DANH MỤC VĂN BẢN PHÁP LUẬT VỪA CẬP NHẬT','Tình trạng hiệu lực tính đến ngày '+NV+'. Bấm vào số hiệu hoặc "Mở văn bản" để mở trang trên thuvienphapluat.vn, sau đó chọn thẻ "Tải về".',12)
K=[('STT',5.5),('Số hiệu',25),('Loại',12),('Tên văn bản',38),('Ngày ban hành',12.5),('Ngày hiệu lực',12.5),('Tình trạng hiệu lực',15),('Nhóm cập nhật',19),('Nội dung vừa cập nhật',32),('Lưu ý khi sử dụng',46),('thuvienphapluat.vn',19),('Nguồn chính thức',15)]
H=4;dau(ws,H,K);r=H
for i,(so,nh,nd_,ly) in enumerate(N,1):
    r+=1;v=V[so];u,k=lk(so)
    vals=[i,so,v['loai'],v['ten'],D(v['bh']),D(v['hl']),v['tt'],nh,nd_,ly,'Mở văn bản' if k!='Tìm theo số hiệu' else 'Tìm theo số hiệu','']
    o(ws,r,1,f'=ROW()-{H}','center');o(ws,r,2,so,link=u,b=True);o(ws,r,3,v['loai']);o(ws,r,4,v['ten']);o(ws,r,5,D(v['bh']),'center',fmt=DF)
    o(ws,r,6,D(v['hl']) or '-','center',fmt=DF);to(o(ws,r,7,v['tt']),v['tt']);o(ws,r,8,nh);o(ws,r,9,nd_);o(ws,r,10,ly);o(ws,r,11,vals[10],'center',link=u)
    g=v['ng'];t='vbpl.vn' if 'vbpl.vn' in (g[1] or '') else 'chinhphu.vn' if 'chinhphu.vn' in (g[1] or '') else 'moit.gov.vn' if 'moit.gov.vn' in (g[1] or '') else '-'
    o(ws,r,12,t,'center',link=g[1] if t!='-' else None);cao(ws,r,vals,K)
trang(ws,r,len(K),H);R1=r
# ---- 2. Điều khoản, biểu mẫu hết hiệu lực
w2=wb.create_sheet('Phần không còn hiệu lực')
tieude(w2,'ĐIỀU, PHỤ LỤC, BIỂU MẪU ĐÃ BỊ BÃI BỎ, THAY THẾ HOẶC HẾT HIỆU LỰC','Chỉ thống kê ở cấp Điều, phụ lục, mẫu của các văn bản vừa cập nhật; khoản, điểm sửa đổi phải đọc tại văn bản sửa đổi.',7)
K2=[('STT',5.5),('Số hiệu',19),('Điều, phụ lục, mẫu',40),('Tình trạng',22),('Căn cứ và nội dung thay thế',70),('Văn bản căn cứ',19),('Văn bản căn cứ có hiệu lực từ',15)]
TEN={'13/2011/NĐ-CP':['Phụ lục I, II, III'],'112/2024/NĐ-CP':['Phụ lục I','Phụ lục III','Phụ lục II, VII, VIII, IX, X, XI, XII, XIII'],'71/2024/NĐ-CP':['Phụ lục II','Phụ lục I (Mẫu số 01 đến 17)',None,None],'88/2024/NĐ-CP':['Phụ lục (mẫu quyết định phê duyệt phương án bồi thường, hỗ trợ, tái định cư)'],
'102/2024/NĐ-CP':['Mẫu số 01a','Mẫu số 01b','Mẫu số 01c','Mẫu số 01đ','Mẫu số 01d','Mẫu số 02a, 02b, 02c, 02d, 02đ, 03, 04a, 04b, 04c, 04d, 04đ, 04e, 04g, 04h, 06, 07, 08, 11, 12, 13, 14, 15'],'151/2025/NĐ-CP':['Phụ lục I','Phụ lục II','Phụ lục II - Mẫu số 11',None],'101/2024/NĐ-CP':['Phụ lục - Mẫu số 01/ĐK đến 12/ĐK và 14/ĐK',None],'226/2025/NĐ-CP':['Phụ lục IV'],
'11/2021/NĐ-CP':['Mẫu số 01, 05, 06','Mẫu số 10','Mẫu số 11'],'105/2025/NĐ-CP':['Phụ lục III','Phụ lục IV','Phụ lục V','Phụ lục VIII (biểu mẫu PC)'],'103/2024/NĐ-CP':['Phụ lục (biểu mẫu)'],'01/2026/TT-BCT':['Mẫu 06a','Mẫu 06b','Mẫu 06c','Mẫu 10a','Mẫu 10b','Mẫu 10c','Mẫu 11a','Mẫu 11b','Mẫu 11c','Phụ lục IX'],'05/2025/NĐ-CP':['Phụ lục sửa đổi Nghị định 08/2022/NĐ-CP']}
CC={'13/2011/NĐ-CP':'25/2019/NĐ-CP','112/2024/NĐ-CP':'226/2025/NĐ-CP','71/2024/NĐ-CP':'226/2025/NĐ-CP','88/2024/NĐ-CP':'226/2025/NĐ-CP','102/2024/NĐ-CP':'226/2025/NĐ-CP','151/2025/NĐ-CP':['49/2026/NĐ-CP','49/2026/NĐ-CP','226/2025/NĐ-CP'],'101/2024/NĐ-CP':'151/2025/NĐ-CP','226/2025/NĐ-CP':'49/2026/NĐ-CP','11/2021/NĐ-CP':['44/2026/NĐ-CP','65/2025/NĐ-CP','65/2025/NĐ-CP'],'105/2025/NĐ-CP':'347/2026/NĐ-CP','103/2024/NĐ-CP':'291/2025/NĐ-CP','01/2026/TT-BCT':'26/2026/TT-BCT','05/2025/NĐ-CP':'48/2026/NĐ-CP'}
def gop(a):
    a=[int(x) for x in a];R=[];i=0
    while i<len(a):
        j=i
        while j+1<len(a) and a[j+1]==a[j]+1: j+=1
        R+= [f'{a[i]} đến {a[j]}'] if j-i>1 else [str(x) for x in a[i:j+1]];i=j+1
    return ('Điều ' if len(R)==1 and len(a)==1 else 'Các Điều ')+', '.join(R)
NH={'':'Hết hiệu lực một phần','đã được sửa đổi':'Đã được sửa đổi','đã bị thay thế':'Đã bị thay thế','đã bãi bỏ':'Đã bãi bỏ','hết hiệu lực':'Hết hiệu lực','hết hiệu lực một phần':'Hết hiệu lực một phần'}
dau(w2,H,K2);r=H;thieu=[]
for so in [x[0] for x in N]:
    X=[]
    for ds,nh,t in DD.get(so,[]):
        m=re.search(r'(\d+/\d{4}/NĐ-CP)',t);X.append((gop(sorted(ds,key=int)),NH[nh],t,m[1]))
    for i,(rx,nh,t) in enumerate(CB.get(so,[])):
        n=TEN[so][i]
        if n is None: continue
        c=CC[so];c=c if isinstance(c,str) else c[i];X.append((n,NH[nh] if (so,nh)!=('103/2024/NĐ-CP','') else 'Sửa đổi, bãi bỏ một phần',t.strip(),c))
    for n,nh,t,c in X:
        t=t.replace('Không dùng số liệu dưới đây','Không dùng số liệu tại phụ lục cũ').replace('Mẫu này đã','Đã').replace('Phụ lục này đã bị','Đã bị').replace('(đã sửa đổi tại đây)','(đã sửa đổi tại Nghị định 05/2025/NĐ-CP)')
        r+=1;vals=[0,so,n,nh,t,c,'']
        o(w2,r,1,f'=ROW()-{H}','center');o(w2,r,2,so,link=lk(so)[0],b=True);o(w2,r,3,n);o(w2,r,4,nh);o(w2,r,5,t);o(w2,r,6,c,link=lk(c)[0]);o(w2,r,7,D(V[c]['hl'] if c in V else NGOAI[c]),'center',fmt=DF);cao(w2,r,vals,K2)
trang(w2,r,len(K2),H);R2=r
assert set(DD)|set(CB)<={x[0] for x in N},(set(DD)|set(CB))-{x[0] for x in N}
# ---- 3. Toàn bộ danh mục
w3=wb.create_sheet('Toàn bộ danh mục')
TB=[v for v in V.values() if v['so']!='1538/QĐ-BXD']
tieude(w3,'TOÀN BỘ DANH MỤC VĂN BẢN TRÊN TRANG TRA CỨU','Tình trạng hiệu lực tính đến ngày '+NV+'. Cột "Kiểu liên kết" cho biết liên kết mở thẳng văn bản hay mở trang tìm kiếm theo số hiệu.',10)
K3=[('STT',5.5),('Số hiệu',28),('Loại',14),('Tên văn bản',58),('Ngày ban hành',12.5),('Ngày hiệu lực',12.5),('Tình trạng hiệu lực',17),('Bị thay thế, bãi bỏ bởi',21),('Lĩnh vực',28),('thuvienphapluat.vn',19),('Kiểu liên kết',17),('Nguồn chính thức',15)]
dau(w3,H,K3);r=H
for v in TB:
    r+=1;so=v['so'];dt_=v['loai']=='Dự thảo';u,k=(None,'Dự thảo, chưa có số hiệu') if dt_ else lk(so)
    bi=', '.join(v['bi']);bi+=f" (từ {D(v['het']):%d/%m/%Y})" if bi and v['het']>NGAY else '';tt=v['tt'];ten=v['ten']
    if so=='38/2026/TT-BXD': ten+=' (đã được sửa đổi bởi Thông tư 85/2026/TT-BXD theo Quyết định 2121/QĐ-BXD; chưa đối chiếu nội dung)';tt='Còn hiệu lực, đã sửa đổi'
    nhan='-' if dt_ else 'Mở văn bản' if k!='Tìm theo số hiệu' else 'Tìm văn bản'
    o(w3,r,1,f'=ROW()-{H}','center');o(w3,r,2,so,link=u,b=True);o(w3,r,3,v['loai']);o(w3,r,4,ten);o(w3,r,5,D(v['bh']) or '-','center',fmt=DF);o(w3,r,6,D(v['hl']) or '-','center',fmt=DF)
    to(o(w3,r,7,tt),tt);o(w3,r,8,bi or '-');o(w3,r,9,v['lv']);o(w3,r,10,nhan,'center',link=u);o(w3,r,11,k,'center')
    g=v['ng'];h=re.search(r'https?://([^/]+)',g[1] or '');h=h[1] if h else ''
    t=next((d for d in ('vbpl.vn','chinhphu.vn','moit.gov.vn','moc.gov.vn') if h.endswith(d)),'')
    o(w3,r,12,t or '-','center',link=g[1] if t else None);cao(w3,r,['',so,v['loai'],ten,'','',tt,bi,v['lv'],'',k,''],K3)
trang(w3,r,len(K3),H);R3=r
# ---- 4. Ghi chú
w4=wb.create_sheet('Ghi chú')
tieude(w4,'TỔNG HỢP VÀ GHI CHÚ SỬ DỤNG','Lập ngày '+NV+'.',3)
w4.column_dimensions['A'].width=52;w4.column_dimensions['B'].width=16;w4.column_dimensions['C'].width=52
def bang(r,t,rows,tong):
    for i,h in enumerate((t,'Số văn bản'),1):
        c=w4.cell(r,i,h);c.font=Font(name=F,size=11,bold=True,color='FFFFFF');c.fill=HF;c.border=BD;c.alignment=Alignment(horizontal='left' if i==1 else 'center',vertical='center')
    s=r+1
    for n,f in rows: r+=1;o(w4,r,1,n);o(w4,r,2,f,'center')
    r+=1;o(w4,r,1,tong,b=True);o(w4,r,2,f'=SUM(B{s}:B{r-1})','center',b=True);return r+2
s1="'Văn bản vừa cập nhật'";s3="'Toàn bộ danh mục'"
r=bang(4,'Văn bản vừa cập nhật, theo nhóm',[(g,f'=COUNTIF({s1}!$H${H+1}:$H${R1},A{5+i})') for i,g in enumerate((A,B,C,G,S,MO))],'Cộng')
q=r+1
TTs=['Còn hiệu lực','Còn hiệu lực, đã sửa đổi','Hết hiệu lực một phần','Chưa có hiệu lực','Hết hiệu lực','Bản hợp nhất','Dự thảo']
r=bang(r,'Toàn bộ danh mục, theo tình trạng hiệu lực',[(g,f'=COUNTIF({s3}!$G${H+1}:$G${R3},A{q+i})') for i,g in enumerate(TTs)],'Cộng')
q=r+1
r=bang(r,'Toàn bộ danh mục, theo kiểu liên kết',[(g,f'=COUNTIF({s3}!$K${H+1}:$K${R3},A{q+i})') for i,g in enumerate(('Trang văn bản','Dựng theo mã','Tìm theo số hiệu','Dự thảo, chưa có số hiệu'))],'Cộng')
GC=['1. "Trang văn bản": địa chỉ lấy từ kết quả tra cứu, đã đối chiếu số hiệu trong địa chỉ hoặc tên văn bản. thuvienphapluat.vn chặn truy cập tự động nên từng trang chưa được mở kiểm tra.',
'2. "Dựng theo mã": địa chỉ lập theo mã số văn bản, chưa đối chiếu. "Tìm theo số hiệu": chưa có địa chỉ trang riêng, liên kết mở trang tìm kiếm theo số hiệu, chưa bấm thử.',
'3. Tải tệp Word, PDF: đăng nhập thuvienphapluat.vn trên trình duyệt mặc định trước khi bấm liên kết, rồi chọn thẻ "Tải về" tại trang văn bản.',
'4. thuvienphapluat.vn là nguồn tra cứu, không phải nguồn chính thức. Hồ sơ trình cơ quan Nhà nước phải đối chiếu Công báo hoặc vbpl.vn.',
'5. Việc thay Phụ lục IX và 9 mẫu của Thông tư 01/2026/TT-BCT ghi theo nguồn thứ cấp, chưa đối chiếu bản gốc Thông tư 26/2026/TT-BCT.']
w4.cell(r,1,'Ghi chú').font=Font(name=F,size=12,bold=True,color='1F3864')
for g in GC:
    r+=1;w4.merge_cells(start_row=r,start_column=1,end_row=r,end_column=3);c=w4.cell(r,1,g);c.font=Font(name=F,size=11);c.alignment=Alignment(wrap_text=True,vertical='top');w4.row_dimensions[r].height=math.ceil(len(g)/112)*15.5+5
w4.sheet_view.showGridLines=False;w4.page_setup.orientation='landscape';w4.page_setup.paperSize=9;w4.page_setup.fitToWidth=1;w4.page_setup.fitToHeight=0;w4.sheet_properties.pageSetUpPr.fitToPage=True
# ---- 5. Phân loại theo chủ đề
from collections import Counter
CD=['Đầu tư','Doanh nghiệp, vốn nhà nước','Đấu thầu, đầu tư công','Quy hoạch','Đất đai, giải phóng mặt bằng','Biển, hàng hải','Xây dựng','Chi phí, hợp đồng xây dựng','Môi trường, rừng, nước','PCCC, bảo vệ công trình','Dầu khí, kinh doanh khí','Điện lực, điện khí LNG','Hóa chất, an toàn lao động','Văn bản chung']
ANH=[sum(cd in v['lv'].split('; ') for v in TB) for cd in CD]
HANG=['Bộ luật','Luật','Nghị quyết','Nghị định','Quyết định','Thông tư','Văn bản hợp nhất','Dự thảo']
w5=wb.create_sheet('Phân loại theo chủ đề',0)
tieude(w5,'PHÂN LOẠI VĂN BẢN PHÁP LUẬT THEO CHỦ ĐỀ','14 chủ đề, xếp theo thứ bậc văn bản rồi đến ngày ban hành mới nhất; văn bản hết hiệu lực xếp cuối nhóm. Tình trạng hiệu lực tính đến ngày '+NV+'.',10)
K5=[('STT',6),('Số hiệu',28),('Loại',14),('Tên văn bản',62),('Ngày ban hành',12.5),('Ngày hiệu lực',12.5),('Tình trạng hiệu lực',17),('Bị thay thế, bãi bỏ bởi',21),('Chủ đề khác có liên quan',28),('thuvienphapluat.vn',19),('Nguồn chính thức',15),('Chủ đề',28)]
dau(w5,H,K5);r=H;DAU={};MOI={x[0] for x in N}
BF=PatternFill('solid',fgColor='D9E2F3')
for i,(cd,sl) in enumerate(zip(CD,ANH),1):
    G5=[v for v in TB if cd in v['lv'].split('; ')];assert len(G5)==sl,(cd,len(G5))
    G5.sort(key=lambda v:v['bh'] or '',reverse=True);G5.sort(key=lambda v:(v['tt']=='Hết hiệu lực',HANG.index(v['loai'])))
    r+=1;DAU[cd]=r
    for c in range(1,len(K5)+1):
        x=w5.cell(r,c);x.fill=BF;x.border=Border(top=vien,bottom=vien);x.font=Font(name=F,size=12,bold=True,color='1F3864');x.alignment=Alignment(vertical='center')
    w5.cell(r,1,f'{i}. {cd} ({sl} văn bản)');w5.row_dimensions[r].height=22
    for n,v in enumerate(G5,1):
        r+=1;so=v['so'];dt_=v['loai']=='Dự thảo';u,k=(None,'') if dt_ else lk(so);tt=v['tt'];ten=v['ten']
        if so=='38/2026/TT-BXD': ten+=' (đã được sửa đổi bởi Thông tư 85/2026/TT-BXD; chưa đối chiếu nội dung)';tt='Còn hiệu lực, đã sửa đổi'
        bi=', '.join(v['bi']);bi+=f" (từ {D(v['het']):%d/%m/%Y})" if bi and v['het']>NGAY else ''
        kh='; '.join(l for l in v['lv'].split('; ') if l!=cd)
        o(w5,r,1,n,'center');o(w5,r,2,so,link=u,b=True);o(w5,r,3,v['loai']);o(w5,r,4,ten);o(w5,r,5,D(v['bh']) or '-','center',fmt=DF);o(w5,r,6,D(v['hl']) or '-','center',fmt=DF)
        to(o(w5,r,7,tt),tt);o(w5,r,8,bi or '-');o(w5,r,9,kh or '-');o(w5,r,10,'-' if dt_ else 'Mở văn bản' if k!='Tìm theo số hiệu' else 'Tìm văn bản','center',link=u)
        g=v['ng'];h=re.search(r'https?://([^/]+)',g[1] or '');h=h[1] if h else ''
        t=next((d for d in ('vbpl.vn','chinhphu.vn','moit.gov.vn','moc.gov.vn') if h.endswith(d)),'')
        o(w5,r,11,t or '-','center',link=g[1] if t else None);o(w5,r,12,cd)
        cao(w5,r,['',so,v['loai'],ten,'','',tt,bi,kh,'','',cd],K5)
trang(w5,r,len(K5),H);R5=r
# ---- 6. Bảng chủ đề
w6=wb.create_sheet('Chủ đề',0)
tieude(w6,'SỐ LƯỢNG VĂN BẢN THEO CHỦ ĐỀ','Bấm vào tên chủ đề để chuyển đến danh sách văn bản của nhóm đó.',3)
K6=[('STT',6),('Chủ đề',36),('Số văn bản',13),('Còn hiệu lực',13),('Còn hiệu lực, đã sửa đổi',15),('Hết hiệu lực một phần',15),('Chưa có hiệu lực',13),('Hết hiệu lực',13),('Bản hợp nhất',13),('Dự thảo',11)]
dau(w6,H,K6);s5="'Phân loại theo chủ đề'";r=H
for i,cd in enumerate(CD,1):
    r+=1;o(w6,r,1,i,'center');x=o(w6,r,2,cd,b=True)
    from openpyxl.worksheet.hyperlink import Hyperlink
    x.hyperlink=Hyperlink(ref=x.coordinate,location=f"{s5}!A{DAU[cd]}");x.font=Font(name=F,size=11,bold=True,color=xanh,underline='single')
    o(w6,r,3,f'=COUNTIF({s5}!$L${H+1}:$L${R5},B{r})','center',b=True)
    for c in range(4,11): o(w6,r,c,f'=COUNTIFS({s5}!$L${H+1}:$L${R5},$B{r},{s5}!$G${H+1}:$G${R5},{L(c)}${H})','center')
    w6.row_dimensions[r].height=20
e=r;nhieu=[v for v in TB if '; ' in v['lv']]
r+=1;o(w6,r,1,'');o(w6,r,2,'Cộng lượt xếp nhóm',b=True)
for c in range(3,11): o(w6,r,c,f'=SUM({L(c)}{H+1}:{L(c)}{e})','center',b=True)
r+=1;o(w6,r,1,'');o(w6,r,2,'Tất cả chủ đề (không tính trùng)',b=True);o(w6,r,3,f"=COUNTA('Toàn bộ danh mục'!$B${H+1}:$B${R3})",'center',b=True)
for k in (r-1,r): w6.row_dimensions[k].height=20
r+=2
for g in (f'Số lượt xếp nhóm lớn hơn số văn bản vì {len(nhieu)} văn bản thuộc từ 2 chủ đề trở lên, được liệt kê ở từng nhóm:',)+tuple(f"- {v['so']}: {v['lv']}" for v in nhieu):
    w6.cell(r,1,g).font=Font(name=F,size=11);r+=1
trang(w6,H+len(CD)+2,len(K6),H);w6.auto_filter.ref=None;w6.page_setup.fitToHeight=1;w6.print_title_rows=None;w5.print_area=f'A1:K{R5}';w6.freeze_panes=None
wb.active=0
for x in wb: x.sheet_view.tabSelected=(x.title=='Chủ đề')
wb.properties.title='Danh mục văn bản pháp luật dự án khí';wb.properties.creator=''
out='../out/Danh_muc_van_ban_cap_nhat.xlsx';wb.save(out);print(R1-H,R2-H,R3-H)
