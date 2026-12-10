"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/phan_loai.py
Nhiệm vụ  : Phân loại dữ liệu (giai đoạn Giữa).
            Chia mỗi căn nhà vào các NHÓM có ý nghĩa bằng cách thêm cột nhãn mới.

Các hàm trong file:
    phan_khuc_gia(df)   -> Thêm cột PhanKhuc: Bình dân / Trung cấp / Cao cấp / Hạng sang
    phan_khu_vuc(df)    -> Thêm cột KhuVuc: Trung tâm / Mở rộng (theo quận)
    phan_loai(df)       -> Gọi cả 2 hàm trên

Lưu ý: "Phân loại" ở đây là CHIA NHÓM (pd.cut, map),
       khác với "phân loại" (classification) trong học máy.
"""
import pandas as pd

MOC_GIA = [0, 3, 7, 15, float("inf")]                       # đơn vị: tỷ đồng
NHAN_GIA = ["Bình dân", "Trung cấp", "Cao cấp", "Hạng sang"]

QUAN_TRUNG_TAM = ["Hoàn Kiếm", "Ba Đình", "Đống Đa", "Hai Bà Trưng"]


def phan_khuc_gia(df):
    """Thêm cột PhanKhuc dựa trên giá: <3, 3–7, 7–15, >15 tỷ."""
    df = df.copy()
    df["PhanKhuc"] = pd.cut(df["Gia"], bins=MOC_GIA, labels=NHAN_GIA)
    return df


def phan_khu_vuc(df):
    """Thêm cột KhuVuc: 4 quận trung tâm cũ là 'Trung tâm', còn lại là 'Mở rộng'."""
    df = df.copy()
    df["KhuVuc"] = df["Quan"].isin(QUAN_TRUNG_TAM).map({True: "Trung tâm", False: "Mở rộng"})
    return df


def phan_loai(df):
    """Thêm cả 2 cột PhanKhuc và KhuVuc."""
    df = phan_khuc_gia(df)
    df = phan_khu_vuc(df)
    return df


# Chạy thử riêng file này: python -m xu_ly.phan_loai
if __name__ == "__main__":
    from xu_ly.dau_vao import doc_file
    from xu_ly.lam_sach import lam_sach
    bang = phan_loai(lam_sach(doc_file("du_lieu/gia_nha_ha_noi.csv")))
    print(bang[["Quan", "Gia", "PhanKhuc", "KhuVuc"]].head(10))
