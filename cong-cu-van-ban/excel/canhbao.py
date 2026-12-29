# cảnh báo tại từng phụ lục, biểu mẫu đã bị thay thế, bãi bỏ; căn cứ đọc trực tiếp từ văn bản sửa đổi
import re
A='Nghị định 226/2025/NĐ-CP';B='Nghị định 151/2025/NĐ-CP';C='Nghị định 347/2026/NĐ-CP'
T,X,H='đã bị thay thế','đã bãi bỏ','hết hiệu lực'
D='Nghị định 49/2026/NĐ-CP'
M45=f'mẫu thay thế cũng đã hết hiệu lực từ 31/01/2026 (điểm e khoản 3 Điều 16 {D}). '
TINH=f'Trình tự, thủ tục, biểu mẫu do Ủy ban nhân dân cấp tỉnh quy định (khoản 1 Điều 15 {D}).'
M45+=TINH
CB={
'13/2011/NĐ-CP':[(r'Phụ lục (I|II|III)\b',T,'Phụ lục này đã bị thay thế toàn bộ bởi phụ lục cùng số của Nghị định 25/2019/NĐ-CP (Điều 2), hiệu lực từ 22/4/2019. Không dùng số liệu dưới đây để xác định khoảng cách an toàn.')],
'112/2024/NĐ-CP':[(r'Phụ lục I\b',T,f'Đã bị thay thế bởi Phụ lục II của {A} (khoản 3 Điều 5).'),(r'Phụ lục III\b',T,f'Đã bị thay thế bởi Phụ lục III của {A} (khoản 3 Điều 5).'),(r'Phụ lục (II|VII|VIII|IX|X|XI|XII|XIII)\b',X,f'Đã bị bãi bỏ theo điểm b khoản 5 Điều 7 {A}.')],
'71/2024/NĐ-CP':[(r'PHỤ LỤC II\b',T,f'Đã bị thay thế bởi Phụ lục I của {A} (khoản 19 Điều 1).'),(r'PHỤ LỤC I\b','',f'Mẫu số 01 đến 04 và 08 đến 17 đã bị thay thế bởi Mẫu số 29 đến 42 Phụ lục II của {B}; Mẫu số 05, 06, 07 đã bị bãi bỏ (khoản 1 Điều 7 {A}).'),(r'Mẫu số 16\b',T,f'Đã bị thay thế bởi Mẫu số 41 Phụ lục II của {B} (điểm b khoản 1 Điều 7 {A}).'),(r'Mẫu số 17\b',T,f'Đã bị thay thế bởi Mẫu số 42 Phụ lục II của {B} (điểm b khoản 1 Điều 7 {A}).')],
'88/2024/NĐ-CP':[(r'(PHỤ LỤC|Phụ lục)\b',H,f'Mẫu quyết định phê duyệt phương án bồi thường, hỗ trợ, tái định cư đã bị thay thế bởi Mẫu số 44 Phụ lục II của {B} (điểm a khoản 2 Điều 7 {A}); {M45}')],
'102/2024/NĐ-CP':[(r'Mẫu số 01a\b',H,f'Đã bị thay thế bởi Mẫu số 45 Phụ lục II của {B} (điểm a khoản 4 Điều 7 {A}); {M45}'),(r'Mẫu số 01b\b',H,f'Đã bị thay thế bởi Mẫu số 46 Phụ lục II của {B} (điểm a khoản 4 Điều 7 {A}); {M45}'),(r'Mẫu số 01c\b',H,f'Đã bị thay thế bởi Mẫu số 47 Phụ lục II của {B} (điểm a khoản 4 Điều 7 {A}); {M45}'),(r'Mẫu số 01đ',H,f'Đã bị thay thế bởi Mẫu số 48 Phụ lục II của {B} (điểm a khoản 4 Điều 7 {A}); {M45}'),(r'Mẫu số 01d\b',H,f'Đã bị thay thế bởi Phụ lục IV của {A} (khoản 16 Điều 4); Phụ lục IV này cũng đã hết hiệu lực từ 31/01/2026 (điểm g khoản 3 Điều 16 {D}). {TINH}'),(r'Mẫu số (02a|02b|02c|02d|02đ|03|04a|04b|04c|04d|04đ|04e|04g|04h|06|07|08|11|12|13|14|15)(?![\w])',X,f'Đã bị bãi bỏ theo điểm c khoản 4 Điều 7 {A}. {TINH}')],
'151/2025/NĐ-CP':[(r'PHỤ LỤC I\b','',f'Phần lớn Phụ lục I đã hết hiệu lực từ 31/01/2026 (điểm e khoản 3 Điều 16 {D}). Chỉ còn hiệu lực: khoản 6 Mục I Phần III; Phần IV; Phần VI; Phần VIII; và một số điểm, khoản thuộc nội dung C Phần V nêu tại điểm đó. {TINH}'),(r'PHỤ LỤC II\b','',f'Từ 31/01/2026 chỉ còn hiệu lực các Mẫu số 14, 14a, 14b, 14c, 14d, 14đ và 28 đến 43 (điểm e khoản 3 Điều 16 {D}).'),(r'Mẫu số 11\b',X,f'Đã bị bãi bỏ theo điểm c khoản 6 Điều 7 {A}.'),(r'Mẫu số (?!14|2[89]|3\d|4[0-3])\d+[a-zđ]?(?![\w])',H,f'Hết hiệu lực từ 31/01/2026 (điểm e khoản 3 Điều 16 {D}). {TINH}')],
'101/2024/NĐ-CP':[(r'Phụ lục','',f'Các Mẫu số 01/ĐK đến 12/ĐK và 14/ĐK đã hết hiệu lực từ 01/7/2025 (điểm b khoản 4 Điều 21 {B}).'),(r'Mẫu số (?!13)\d+[a-zđ]?/ĐK',H,f'Hết hiệu lực từ 01/7/2025 (điểm b khoản 4 Điều 21 {B}); biểu mẫu thay thế trong Phụ lục II của {B} cũng đã hết hiệu lực từ 31/01/2026 (điểm e khoản 3 Điều 16 {D}). {TINH}')],
'226/2025/NĐ-CP':[(r'(PHỤ LỤC|Phụ lục) IV\b',H,f'Hết hiệu lực từ 31/01/2026 (điểm g khoản 3 Điều 16 {D}). {TINH}')],
'11/2021/NĐ-CP':[(r'Mẫu số (01|05|06)\b','đã được sửa đổi',f'Mẫu này đã được sửa đổi, bổ sung theo điểm d khoản 2 Điều 3 Nghị định 65/2025/NĐ-CP và khoản 2 Điều 45 Nghị định 44/2026/NĐ-CP. Dùng mẫu ban hành kèm theo Nghị định 44/2026/NĐ-CP.'),(r'Mẫu số 10\b','đã được sửa đổi','Mẫu này đã được sửa đổi, bổ sung theo điểm d khoản 2 Điều 3 Nghị định 65/2025/NĐ-CP.'),(r'Mẫu số 11\b',X,'Đã bị bãi bỏ theo điểm e khoản 2 Điều 3 Nghị định 65/2025/NĐ-CP.')],
'105/2025/NĐ-CP':[(r'PHỤ LỤC III\b',T,f'Đã bị thay thế bởi Phụ lục III của {C} (khoản 1 Điều 31).'),(r'PHỤ LỤC IV\b',T,f'Đã bị thay thế bởi Phụ lục IV của {C} (khoản 2 Điều 31).'),(r'PHỤ LỤC V\b',X,f'Đã bị bãi bỏ theo khoản 3 Điều 30 {C}.'),(r'PHỤ LỤC VIII\b','',f'Mẫu số PC01, PC11, PC12 đã bị thay thế; Mẫu số PC15, PC16, PC17, PC19, PC20, PC21 đã bị bãi bỏ; có bổ sung Mẫu số PC24 (khoản 4 Điều 30 và Điều 31 {C}).')],
'103/2024/NĐ-CP':[(r'(PHỤ LỤC|Phụ lục)','','Một số mẫu đã được sửa đổi, bổ sung, bãi bỏ theo khoản 21 Điều 1 Nghị định 291/2025/NĐ-CP. Đối chiếu trước khi dùng.')],
'01/2026/TT-BCT':[(r'Mẫu 06a\b',T,'Đã bị thay thế bởi Mẫu 04 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 06b\b',T,'Đã bị thay thế bởi Mẫu 05 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 06c\b',T,'Đã bị thay thế bởi Mẫu 06 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 10a\b',T,'Đã bị thay thế bởi Mẫu 07 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 10b\b',T,'Đã bị thay thế bởi Mẫu 08 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 10c\b',T,'Đã bị thay thế bởi Mẫu 09 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 11a\b',T,'Đã bị thay thế bởi Mẫu 10 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 11b\b',T,'Đã bị thay thế bởi Mẫu 11 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Mẫu 11c\b',T,'Đã bị thay thế bởi Mẫu 12 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.'),(r'Phụ lục IX\b',T,'Đã bị thay thế bởi Mẫu 13 Phần III Phụ lục Thông tư 26/2026/TT-BCT (khoản 10 Điều 24), hiệu lực từ 29/5/2026.')],
'05/2025/NĐ-CP':[(r'PHỤ LỤC\. SỬA ĐỔI','','Phụ lục II, III, IV, XXV, XXVI, XXVII, XXVIII, XXXIII của Nghị định 08/2022/NĐ-CP (đã sửa đổi tại đây) tiếp tục bị thay thế theo Điều 35 Nghị định 48/2026/NĐ-CP; Phụ lục VIII, IX, X, XI, XIII, XIV, XV, XXI bị bãi bỏ theo khoản 2 Điều 36 Nghị định 48/2026/NĐ-CP.')],
}
def r(*a):
    L=[]
    for x in a: L+= [str(x)] if not isinstance(x,tuple) else [str(i) for i in range(x[0],x[1]+1)]
    return L
# Điều bị bãi bỏ, hết hiệu lực toàn bộ: (danh sách Điều, nhãn, ghi chú)
DD={
'13/2011/NĐ-CP':[(r(3),X,'Đã bị bãi bỏ theo khoản 1 Điều 4 Nghị định 25/2019/NĐ-CP, từ 22/4/2019.'),(r(7),X,'Đã bị bãi bỏ theo khoản 3 Điều 4 Nghị định 25/2019/NĐ-CP, từ 22/4/2019.')],
'08/2022/NĐ-CP':[(r(28,29),X,'Đã bị bãi bỏ theo điểm a khoản 1 Điều 36 Nghị định 48/2026/NĐ-CP.'),(r((77,88)),X,'Chương VI đã bị bãi bỏ theo khoản 2 Điều 22 Nghị định 110/2026/NĐ-CP, từ 25/5/2026.')],
'71/2024/NĐ-CP':[(r(11,16,17,(24,29),37),H,f'Hết hiệu lực từ 31/01/2026 (điểm a khoản 3 Điều 16 {D}).')],
'101/2024/NĐ-CP':[(r(7),X,f'Đã bị bãi bỏ theo điểm c khoản 3 Điều 7 {A}.'),(r(21,22,(28,49),60),H,f'Hết hiệu lực từ 01/7/2025 (điểm b khoản 4 Điều 21 {B}).')],
'102/2024/NĐ-CP':[(r(20,21,23,44,45,48,49,51,52,53,60,64,66,68,73,106,107),H,f'Hết hiệu lực từ 01/7/2025 (điểm c khoản 4 Điều 21 {B}).'),(r(32,33,34,50,65),H,f'Hết hiệu lực từ 31/01/2026 (điểm c khoản 3 Điều 16 {D}).')],
'112/2024/NĐ-CP':[(r(11,12,13),H,f'Hết hiệu lực từ 01/7/2025 (điểm d khoản 4 Điều 21 {B}).')],
'151/2025/NĐ-CP':[(r(4,10,11,19,20),H,f'Hết hiệu lực từ 31/01/2026 (điểm đ khoản 3 Điều 16 {D}).'),(r(5),'hết hiệu lực một phần',f'Hết hiệu lực từ 31/01/2026, trừ điểm i khoản 1, điểm g khoản 2 và điểm d khoản 5 (điểm đ khoản 3 Điều 16 {D}).'),(r(9),'hết hiệu lực một phần',f'Hết hiệu lực từ 31/01/2026, trừ khoản 3, điểm i và điểm m khoản 4 (điểm đ khoản 3 Điều 16 {D}).')],
'103/2024/NĐ-CP':[(r(3,23),X,'Đã bị bãi bỏ theo khoản 3 Điều 14 Nghị định 50/2026/NĐ-CP, từ 31/01/2026.')],
'105/2025/NĐ-CP':[(r(10),X,f'Đã bị bãi bỏ theo khoản 1 Điều 30 {C}, từ 15/9/2026.')],
'217/2026/NĐ-CP':[(r(74),X,f'Đã bị bãi bỏ theo Điều 39 {C}, từ 15/9/2026.')],
'14/2026/NĐ-CP':[(r(24),X,'Đã bị bãi bỏ theo điểm d khoản 3 Điều 75 Nghị định 217/2026/NĐ-CP, từ 01/7/2026.'),(r(22),H,'Hết hiệu lực từ 01/7/2026 (điểm c khoản 4 Điều 57 Nghị định 212/2026/NĐ-CP).')],
'37/2017/NĐ-CP':[(r(6,10,11,12),X,'Đã bị bãi bỏ theo Điều 78 Nghị định 14/2026/NĐ-CP.')],
'58/2017/NĐ-CP':[(r(99,100),X,'Đã bị bãi bỏ theo khoản 2 Điều 43 Nghị định 14/2026/NĐ-CP.')],
}
def gandieu(so,K):
    R=[];n=0;con={y:(nh,t) for L,nh,t in DD.get(so,[]) for y in L}
    for i,x in enumerate(K):
        if x[0]=='c' and re.match(r'Phần [IVX]+; ',x[1]): x=['t',x[1]]
        if x[0]=='t' and R and R[-1][0]=='c' and re.fullmatch(r'Chương [IVX]+',R[-1][1]) and x[1].isupper(): R[-1][1]+='. '+x[1];continue
        R.append(x)
        if x[0]=='d' and str(x[2]) in con:
            nh,t=con.pop(str(x[2]));x[1]=f'({nh}) '+str(x[1]);R.append(['w',t]);n+=1
    if con: print('CB thiếu Điều',so,list(con))
    return R,n
def gan(so,K):
    K,n=gandieu(so,K);R=[];dung=set()
    for x in K:
        R.append(x)
        if x[0] not in 'lu' or so not in CB: continue
        for j,(rx,nh,t) in enumerate(CB[so]):
            m=re.match(rx,x[1])
            if m:
                if nh: x[1]=x[1][:m.end()]+f' ({nh})'+x[1][m.end():]
                R.append(['w',t]);n+=1;dung.add(j);break
    if so in CB and len(dung)<len(CB[so]): print('CB chưa gắn',so,[CB[so][j][0] for j in range(len(CB[so])) if j not in dung])
    return R,n
