# Bộ công cụ cập nhật trang tra cứu văn bản pháp luật dự án khí

Chỉ áp dụng cho trang `van-ban/`. Không sửa `index.html` ở thư mục gốc và các trang khác.

## Tệp
- `danh-muc.json`: `lv` (14 chủ đề), `vb` (danh mục văn bản). `toan-van.json` và `vb/*.json.gz`: toàn văn.
- `da-bo.json`: văn bản đã bỏ theo yêu cầu của chủ trang, không thêm lại.
- `cho-duyet.json`: quan hệ thay thế, sửa đổi, bãi bỏ đang chờ chủ trang duyệt.
- `ngay.txt`: thời điểm cập nhật gần nhất (giờ Việt Nam).

## Thêm văn bản mới
1. Ghi tệp `tam/moi.json` là danh sách bản ghi:
   `{"so":"123/2027/NĐ-CP","loai":"Nghị định","ten":"Trích yếu, không kèm loại và số hiệu","bh":"2027-01-05","hl":"2027-02-20","cq":"Chính phủ","lv":["dau-khi"],"gc":"1 đến 2 câu lưu ý","nguon":["Cổng TTĐT Chính phủ","https://..."],"thay":[],"sua":[],"bo":[]}`
   - `loai`: Bộ luật, Luật, Nghị quyết, Nghị định, Quyết định, Thông tư, Văn bản hợp nhất.
   - `lv`: dau-tu, doanh-nghiep, dau-thau, quy-hoach, dat-dai, bien, xay-dung, chi-phi, moi-truong, pccc, dau-khi, dien-luc, hoa-chat, chung.
   - `hl` để null nếu chưa xác minh được. `nguon` phải là trang của cơ quan Nhà nước (gov.vn, chinhphu.vn, vbpl.vn, quochoi.vn).
   - Không dùng gạch dài, ngoặc vuông.
2. `python3 them.py tam/moi.json`: văn bản được gắn nhãn "Mới, chờ đối chiếu"; quan hệ với văn bản cũ chỉ ghi vào `cho-duyet.json`.
3. `./dongbo.sh "nội dung" day`: dựng trang, Excel, kiểm tra, đẩy lên nhánh `main`. Kiểm tra không đạt thì không đẩy.

Không có văn bản mới thì vẫn chạy bước 3 để ghi thời điểm rà soát.

## Khi chủ trang duyệt
`python3 duyet.py "SỐ HIỆU"` rồi `./dongbo.sh "Duyệt ..." day`. Chỉ chủ trang mới được yêu cầu việc này; bỏ văn bản cũ hoặc đổi tình trạng hiệu lực cũng phải có yêu cầu của chủ trang.

## Nút "Cập nhật văn bản"
Chỉ hiện trên trình duyệt đã mở trang một lần với `?chu-trang=1`. Tác vụ chỉ chạy được bằng tài khoản Claude của chủ trang.
