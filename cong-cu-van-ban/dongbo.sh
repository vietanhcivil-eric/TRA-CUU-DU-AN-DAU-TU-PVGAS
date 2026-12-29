#!/bin/bash
# Dựng lại trang, tệp HTML, Excel; kiểm tra; có tham số "day" thì đẩy lên nhánh main.
# dùng: ./dongbo.sh "nội dung cập nhật" [day]
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"; C=$PWD; G=$(dirname "$C")
TZ=Asia/Ho_Chi_Minh date '+%Y-%m-%d %H:%M' > ngay.txt; mkdir -p out tam
node du-lieu.js; python3 build.py
(cd excel; node lay.js; python3 -B dung.py)
X=out/Danh_muc_van_ban_cap_nhat.xlsx; R=/mnt/skills/public/xlsx/scripts/recalc.py
[ -f $R ] || { echo "Thiếu công cụ tính lại Excel ($R)"; exit 1; }
python3 $R $X 90 | tee tam/kq.json; grep -q '"status": "success"' tam/kq.json
node kiemtra.js
[ "${2:-}" = day ] || { echo "Chưa đẩy lên GitHub"; exit 0; }
cd "$G"; rm -rf van-ban/vb; cp -r "$C/pub/." van-ban/; cp "$C/$X" van-ban/
git add van-ban cong-cu-van-ban; git diff --cached --stat | tail -12
git -c user.name="vietanhcivil-eric" -c user.email="vietanh.civil@gmail.com" commit -qm "$1"
git pull -q --rebase origin main; git -c push.negotiate=true push -q origin HEAD:main; git log -1 --format=%h
