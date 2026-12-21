"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : xu_ly/ds_dashboard.py
Nhiệm vụ  : Quản lý DANH SÁCH link dashboard Tableau mà người dùng muốn xem.
            Danh sách lưu ra file du_lieu/danh_sach_dashboard.json, nên thêm / sửa / xoá
            ngay trong app là lưu luôn, lần sau mở app vẫn còn, không phải sửa code.
            Phần giao diện nằm ở giao_dien/tab_dashboard.py.

Mỗi dashboard là 1 dict: {"ten": "Tên hiển thị", "link": "https://public.tableau.com/views/..."}

Các hàm trong file:
    doc_danh_sach()            -> Đọc danh sách từ file json (chưa có file thì tạo với dashboard của nhóm)
    luu_danh_sach(ds)          -> Ghi danh sách ra file json
    them(ds, ten, link)        -> Thêm 1 dashboard vào cuối danh sách
    sua(ds, vi_tri, ten, link) -> Sửa dashboard ở vị trí vi_tri
    xoa(ds, vi_tri)            -> Xoá dashboard ở vị trí vi_tri
"""
import json
import os

import du_lieu_chung
from xu_ly.xuat_tableau import LINK_DASHBOARD

FILE_DANH_SACH = os.path.join(du_lieu_chung.THU_MUC_GOC, "du_lieu", "danh_sach_dashboard.json")


# Người làm: Bảo | Dùng bởi: Bảo (tab_dashboard.py)
def doc_danh_sach():
    """Đọc danh sách dashboard; lần đầu chạy (chưa có file) thì tạo với dashboard của nhóm."""
    if not os.path.exists(FILE_DANH_SACH):
        ds = [{"ten": "Giá nhà Hà Nội - Nhóm 01", "link": LINK_DASHBOARD}] if LINK_DASHBOARD else []
        luu_danh_sach(ds)
        return ds
    with open(FILE_DANH_SACH, "r", encoding="utf-8") as f:
        return json.load(f)


# Người làm: Bảo | Dùng bởi: Bảo (tab_dashboard.py)
def luu_danh_sach(ds):
    """Ghi danh sách ra file json (ensure_ascii=False để giữ tiếng Việt có dấu)."""
    with open(FILE_DANH_SACH, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=2)


# Người làm: Bảo | Dùng bởi: Bảo (tab_dashboard.py)
def them(ds, ten, link):
    """Thêm 1 dashboard, trả về danh sách mới."""
    return ds + [{"ten": ten.strip(), "link": link.strip()}]


# Người làm: Bảo | Dùng bởi: Bảo (tab_dashboard.py)
def sua(ds, vi_tri, ten, link):
    """Sửa tên và link của dashboard ở vị trí vi_tri."""
    ds = list(ds)
    ds[vi_tri] = {"ten": ten.strip(), "link": link.strip()}
    return ds


# Người làm: Bảo | Dùng bởi: Bảo (tab_dashboard.py)
def xoa(ds, vi_tri):
    """Xoá dashboard ở vị trí vi_tri."""
    return ds[:vi_tri] + ds[vi_tri + 1:]
