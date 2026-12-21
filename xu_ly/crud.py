"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : xu_ly/crud.py
Nhiệm vụ  : Logic CRUD (Thêm - Xem - Sửa - Xoá) trên bảng dữ liệu.
            Chỉ thao tác pandas; phần nút bấm nằm ở giao_dien/tab_crud.py.

Các hàm trong file:
    kiem_tra_dong(dong)              -> Kiểm tra dữ liệu nhập vào, trả về chuỗi lỗi ("" nếu hợp lệ)
    them_dong(df, dong)              -> Thêm 1 dòng vào cuối bảng
    sua_dong(df, vi_tri, dong)       -> Sửa dòng ở vị trí vi_tri
    xoa_dong(df, vi_tri)             -> Xoá dòng ở vị trí vi_tri
    tinh_lai_cot_phu(df)             -> Tính lại GiaM2, PhanKhuc, KhuVuc sau khi sửa dữ liệu

Mọi hàm đều trả về bảng MỚI đã reset_index, để vị trí dòng trên giao diện
luôn khớp với số thứ tự trong bảng.
"""
import pandas as pd

from xu_ly.lam_sach import them_cot_gia_m2
from xu_ly.phan_loai import phan_loai


# Người làm: Hưng | Dùng bởi: Hưng (tab_crud.py)
def kiem_tra_dong(dong):
    """Trả về thông báo lỗi nếu dữ liệu nhập vô lý, trả về "" nếu hợp lệ."""
    if not str(dong.get("Quan", "")).strip():
        return "Chưa nhập Quận."
    if dong["DienTich"] <= 0:
        return "Diện tích phải lớn hơn 0."
    if dong["Gia"] <= 0:
        return "Giá phải lớn hơn 0."
    return ""


# Người làm: Hưng | Dùng bởi: Hưng (tab_crud.py)
def them_dong(df, dong):
    """Thêm 1 dòng (dict) vào cuối bảng."""
    return pd.concat([df, pd.DataFrame([dong])], ignore_index=True)


# Người làm: Hưng | Dùng bởi: Hưng (tab_crud.py)
def sua_dong(df, vi_tri, dong):
    """Ghi đè các giá trị trong dict dong vào dòng ở vị trí vi_tri."""
    df = df.copy()
    for cot, gia_tri in dong.items():
        df.loc[vi_tri, cot] = gia_tri
    return df.reset_index(drop=True)


# Người làm: Hưng | Dùng bởi: Hưng (tab_crud.py)
def xoa_dong(df, vi_tri):
    """Xoá dòng ở vị trí vi_tri."""
    return df.drop(index=vi_tri).reset_index(drop=True)


# Người làm: Hưng | Dùng bởi: Hưng (tab_crud.py)
def tinh_lai_cot_phu(df):
    """Nếu bảng đã làm sạch (có cột GiaM2) thì tính lại các cột phụ cho dòng mới / dòng vừa sửa."""
    if "GiaM2" in df.columns:
        df = them_cot_gia_m2(df)
        df = phan_loai(df)
    return df
