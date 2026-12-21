"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/phan_loai.py
Nhiệm vụ  : Phân loại dữ liệu (giai đoạn Giữa).
            Chia mỗi căn nhà vào các NHÓM có ý nghĩa bằng cách thêm cột nhãn mới.

Các hàm trong file:
    phan_khuc_gia(df)   -> Thêm cột PhanKhuc: Bình dân / Trung cấp / Cao cấp / Hạng sang
    phan_khu_vuc(df)    -> Thêm cột KhuVuc: Trung tâm / Mở rộng (theo quận)
    phan_nhom_tuoi(df)  -> Thêm cột NhomTuoi: 0–5 năm / 6–15 năm / 16–30 năm / Trên 30 năm
    phan_loai(df)       -> Gọi cả 3 hàm trên

Lưu ý: "Phân loại" ở đây là CHIA NHÓM (pd.cut, map),
       khác với "phân loại" (classification) trong học máy.
"""
import pandas as pd

MOC_GIA = [0, 3, 7, 15, float("inf")]                       # đơn vị: tỷ đồng
NHAN_GIA = ["Bình dân", "Trung cấp", "Cao cấp", "Hạng sang"]

QUAN_TRUNG_TAM = ["Hoàn Kiếm", "Ba Đình", "Đống Đa", "Hai Bà Trưng"]

MOC_TUOI = [-1, 5, 15, 30, float("inf")]                    # đơn vị: năm
NHAN_TUOI = ["0–5 năm", "6–15 năm", "16–30 năm", "Trên 30 năm"]


# Người làm: Dân | Chỉ dùng trong file này
def phan_khuc_gia(df):
    """Thêm cột PhanKhuc dựa trên giá: <3, 3–7, 7–15, >15 tỷ."""
    df = df.copy()
    df["PhanKhuc"] = pd.cut(df["Gia"], bins=MOC_GIA, labels=NHAN_GIA)
    return df


# Người làm: Dân | Chỉ dùng trong file này
def phan_khu_vuc(df):
    """Thêm cột KhuVuc: 4 quận trung tâm cũ là 'Trung tâm', còn lại là 'Mở rộng'."""
    df = df.copy()
    df["KhuVuc"] = df["Quan"].isin(QUAN_TRUNG_TAM).map({True: "Trung tâm", False: "Mở rộng"})
    return df


# Người làm: Dân | Chỉ dùng trong file này
def phan_nhom_tuoi(df):
    """Thêm cột NhomTuoi dựa trên tuổi nhà: 0–5, 6–15, 16–30, trên 30 năm."""
    df = df.copy()
    df["NhomTuoi"] = pd.cut(df["TuoiNha"], bins=MOC_TUOI, labels=NHAN_TUOI)
    return df


# Người làm: Dân | Dùng bởi: Hưng (crud.py, khung_nhap_xuat.py)
def phan_loai(df):
    """Thêm cả 3 cột PhanKhuc, KhuVuc và NhomTuoi."""
    df = phan_khuc_gia(df)
    df = phan_khu_vuc(df)
    df = phan_nhom_tuoi(df)
    return df
