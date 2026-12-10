"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : xu_ly/ds_dashboard.py
Nhiệm vụ  : Quản lý DANH SÁCH link dashboard Tableau mà người dùng muốn xem.
            Danh sách lưu ra file du_lieu/danh_sach_dashboard.json, nên thêm / sửa / xoá
            ngay trong app là lưu luôn, lần sau mở app vẫn còn, không phải sửa code.
            Phần giao diện nằm ở giao_dien/tab_dashboard.py.

Mỗi dashboard là 1 dict: {"ten": "Tên hiển thị", "link": "https://public.tableau.com/views/..."}

Các hàm trong file:
    chuan_hoa_link(link)       -> Sửa link dán vào cho chuẩn: thêm https://, đổi link /authoring/ (trang sửa)
                                  thành /views/ (trang xem), bỏ tham số thừa (:sid, :redirect...)
    doc_danh_sach()            -> Đọc danh sách từ file json (chưa có file thì tạo với dashboard của nhóm)
    luu_danh_sach(ds)          -> Ghi danh sách ra file json
    them(ds, ten, link)        -> Thêm 1 dashboard vào cuối danh sách
    sua(ds, vi_tri, ten, link) -> Sửa dashboard ở vị trí vi_tri
    xoa(ds, vi_tri)            -> Xoá dashboard ở vị trí vi_tri
"""
import json
import os
from urllib.parse import parse_qsl, urlsplit

import du_lieu_chung
from xu_ly.xuat_tableau import LINK_DASHBOARD

FILE_DANH_SACH = os.path.join(du_lieu_chung.THU_MUC_GOC, "du_lieu", "danh_sach_dashboard.json")

# Tham số Tableau tự thêm khi bấm Share, không cần cho việc xem (":redirect=auth" còn bắt đăng nhập)
THAM_SO_BO = {":sid", ":redirect", ":origin"}


def chuan_hoa_link(link):
    """Trả về link xem dashboard gọn gàng; link không phải Tableau Public thì chỉ thêm https://."""
    link = link.strip()
    if not link.startswith("http"):
        link = "https://" + link
    phan = urlsplit(link)
    if "public.tableau.com" not in phan.netloc:
        return link

    duong_dan = phan.path.replace("/authoring/", "/views/", 1)
    if "/views/" not in duong_dan and "/viz/" not in duong_dan:
        return link                       # trang khác của Tableau (trang chủ, profile...) giữ nguyên

    tham_so = [(k, v) for k, v in parse_qsl(phan.query, keep_blank_values=True)
               if k not in THAM_SO_BO and k != ":showVizHome"]
    tham_so.append((":showVizHome", "no"))  # chỉ hiện dashboard, bỏ phần giới thiệu của trang
    chuoi = "&".join(f"{k}={v}" for k, v in tham_so)
    return f"https://{phan.netloc}{duong_dan}?{chuoi}"


def doc_danh_sach():
    """Đọc danh sách dashboard; lần đầu chạy (chưa có file) thì tạo với dashboard của nhóm."""
    if not os.path.exists(FILE_DANH_SACH):
        ds = [{"ten": "Giá nhà Hà Nội - Nhóm 01", "link": LINK_DASHBOARD}] if LINK_DASHBOARD else []
        luu_danh_sach(ds)
        return ds
    with open(FILE_DANH_SACH, "r", encoding="utf-8") as f:
        return json.load(f)


def luu_danh_sach(ds):
    """Ghi danh sách ra file json (ensure_ascii=False để giữ tiếng Việt có dấu)."""
    with open(FILE_DANH_SACH, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=2)


def them(ds, ten, link):
    """Thêm 1 dashboard, trả về danh sách mới."""
    return ds + [{"ten": ten.strip(), "link": chuan_hoa_link(link)}]


def sua(ds, vi_tri, ten, link):
    """Sửa tên và link của dashboard ở vị trí vi_tri."""
    ds = list(ds)
    ds[vi_tri] = {"ten": ten.strip(), "link": chuan_hoa_link(link)}
    return ds


def xoa(ds, vi_tri):
    """Xoá dashboard ở vị trí vi_tri."""
    return ds[:vi_tri] + ds[vi_tri + 1:]
