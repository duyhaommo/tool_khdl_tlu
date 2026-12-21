"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : xu_ly/lam_sach.py
Nhiệm vụ  : Làm sạch và chuẩn hoá dữ liệu giá nhà (giai đoạn Đầu vào).

Các hàm trong file (chạy theo đúng thứ tự):
    xoa_trung_lap(df)        -> Bước 1: Xoá các dòng trùng lặp hoàn toàn
    chuan_hoa_chu(df)        -> Bước 2: Bỏ khoảng trắng thừa, viết hoa chữ cái đầu (Quan, LoaiHinh)
    chuyen_kieu_so(df)       -> Bước 3: Đổi các cột số về kiểu số, chữ sai (vd "Thỏa thuận") -> NaN
    xu_ly_gia_tri_thieu(df)  -> Bước 4: Bỏ dòng thiếu Giá / Quận / Loại hình; cột số khác điền trung vị
    loai_ngoai_lai(df)       -> Bước 5: Bỏ diện tích / giá vô lý (âm, quá lớn)
    them_cot_gia_m2(df)      -> Bước 6: Thêm cột GiaM2 (triệu đồng / m²)
    lam_sach_co_bao_cao(df)  -> Chạy 6 bước, trả về (bảng sạch, số dòng bị loại ở từng bước)
    lam_sach(df)             -> Chạy 6 bước, chỉ trả về bảng sạch

Quy tắc gán lại:
    Hàm gọi trên CẢ BẢNG trả về bảng  -> df = df.drop_duplicates()
    Hàm gọi trên MỘT CỘT trả về cột   -> df["Gia"] = df["Gia"].fillna(...)
"""
import pandas as pd

COT_SO = ["DienTich", "SoPhongNgu", "SoTang", "Gia", "TuoiNha", "SoTienIch"]
COT_CHU = ["Quan", "LoaiHinh"]


# Người làm: Hưng | Chỉ dùng trong file này
def xoa_trung_lap(df):
    """Bước 1: Xoá các dòng trùng lặp hoàn toàn."""
    return df.drop_duplicates()


# Người làm: Hưng | Chỉ dùng trong file này
def chuan_hoa_chu(df):
    """Bước 2: Bỏ khoảng trắng đầu/cuối, viết hoa chữ cái đầu mỗi từ; ô chỉ có khoảng trắng -> trống."""
    df = df.copy()
    for cot in COT_CHU:
        df[cot] = df[cot].str.strip().str.title().replace("", pd.NA)
    return df


# Người làm: Hưng | Chỉ dùng trong file này
def chuyen_kieu_so(df):
    """Bước 3: Đổi các cột số sang kiểu số; giá trị không phải số thành NaN."""
    df = df.copy()
    for cot in COT_SO:
        df[cot] = pd.to_numeric(df[cot], errors="coerce")
    return df


# Người làm: Hưng | Chỉ dùng trong file này
def xu_ly_gia_tri_thieu(df):
    """Bước 4: Bỏ dòng thiếu Giá / Quận / Loại hình (không đoán được), cột số khác điền trung vị."""
    df = df.dropna(subset=["Gia", "Quan", "LoaiHinh"]).copy()
    for cot in ["DienTich", "SoPhongNgu", "SoTang", "TuoiNha", "SoTienIch"]:
        df[cot] = df[cot].fillna(df[cot].median())
    return df


# Người làm: Hưng | Chỉ dùng trong file này
def loai_ngoai_lai(df):
    """Bước 5: Giữ diện tích 10–1000 m² và giá 0.3–200 tỷ."""
    df = df[(df["DienTich"] >= 10) & (df["DienTich"] <= 1000)]
    df = df[(df["Gia"] >= 0.3) & (df["Gia"] <= 200)]
    return df


# Người làm: Hưng | Dùng bởi: Hưng (crud.py)
def them_cot_gia_m2(df):
    """Bước 6: Thêm cột GiaM2 = giá (đổi ra triệu) / diện tích."""
    df = df.copy()
    df["GiaM2"] = (df["Gia"] * 1000 / df["DienTich"]).round(1)
    return df


# Người làm: Hưng | Dùng bởi: Hưng (khung_nhap_xuat.py)
def lam_sach_co_bao_cao(df):
    """Chạy đủ 6 bước, đếm số dòng bị loại ở từng bước để app báo cho người dùng."""
    bao_cao = {}
    truoc = len(df)
    df = xoa_trung_lap(df)
    bao_cao["trùng lặp"] = truoc - len(df)

    df = chuan_hoa_chu(df)
    df = chuyen_kieu_so(df)

    truoc = len(df)
    df = xu_ly_gia_tri_thieu(df)
    bao_cao["thiếu dữ liệu / sai giá"] = truoc - len(df)

    truoc = len(df)
    df = loai_ngoai_lai(df)
    bao_cao["ngoại lai"] = truoc - len(df)

    df = them_cot_gia_m2(df)
    return df.reset_index(drop=True), bao_cao


# Người làm: Hưng | Hiện chưa file nào gọi
def lam_sach(df):
    """Chạy đủ 6 bước làm sạch, trả về bảng sạch đã đánh lại số thứ tự."""
    return lam_sach_co_bao_cao(df)[0]
