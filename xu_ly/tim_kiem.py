"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/tim_kiem.py
Nhiệm vụ  : Logic tìm kiếm và lọc dữ liệu. Phần giao diện nằm ở giao_dien/khung_tim_kiem.py.

Các hàm trong file:
    tim_tu_khoa(df, tu_khoa)            -> Giữ dòng có Quận hoặc Loại hình chứa từ khoá
    loc_theo_quan(df, quan)             -> Giữ dòng thuộc 1 quận ("Tất cả" thì không lọc)
    loc_khoang_gia(df, gia_min, gia_max) -> Giữ dòng có giá trong khoảng [min, max]
    loc_tong_hop(df, tu_khoa, quan, gia_min, gia_max) -> Áp dụng cả 3 bộ lọc trên

Lưu ý: các hàm phải chạy được cả trên bảng CHƯA làm sạch (cột Gia có thể còn chữ
như "Thỏa thuận"), nên luôn đổi về số / chuỗi trước khi so sánh.
"""
import pandas as pd


# Người làm: Dân | Chỉ dùng trong file này
def tim_tu_khoa(df, tu_khoa):
    """Tìm không phân biệt hoa thường trong cột Quan và LoaiHinh."""
    if not tu_khoa:
        return df
    co_trong_quan = df["Quan"].astype(str).str.contains(tu_khoa, case=False, regex=False)
    co_trong_loai = df["LoaiHinh"].astype(str).str.contains(tu_khoa, case=False, regex=False)
    return df[co_trong_quan | co_trong_loai]


# Người làm: Dân | Chỉ dùng trong file này
def loc_theo_quan(df, quan):
    """Giữ các dòng thuộc quận được chọn."""
    if quan == "Tất cả":
        return df
    return df[df["Quan"] == quan]


# Người làm: Dân | Chỉ dùng trong file này
def loc_khoang_gia(df, gia_min, gia_max):
    """Giữ các dòng có giá nằm trong khoảng (tính cả 2 đầu); giá không phải số thì bị loại."""
    gia = pd.to_numeric(df["Gia"], errors="coerce")     # "Thỏa thuận" -> NaN
    return df[gia.between(gia_min, gia_max)]


# Người làm: Dân | Dùng bởi: Dân (khung_tim_kiem.py)
def loc_tong_hop(df, tu_khoa, quan, gia_min, gia_max):
    """Áp dụng lần lượt cả 3 bộ lọc."""
    df = tim_tu_khoa(df, tu_khoa)
    df = loc_theo_quan(df, quan)
    df = loc_khoang_gia(df, gia_min, gia_max)
    return df
