"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/thao_tac.py
Nhiệm vụ  : Logic THAO TÁC với dữ liệu: sắp xếp, nhóm & tính, lấy top N.
            Phần giao diện nằm ở giao_dien/khung_thao_tac.py.

Các hàm trong file:
    sap_xep(df, cot, tang_dan)                    -> Sắp xếp bảng theo 1 cột
    nhom_va_tinh(df, cot_nhom, cot_tinh, phep)    -> Gom nhóm theo 1 cột, tính 1 phép trên cột số
    lay_top(df, cot, n, lon_nhat)                 -> Lấy n dòng có giá trị lớn nhất / nhỏ nhất

Biến:
    PHEP_TINH  -> Từ điển {tên tiếng Việt: tên hàm pandas} cho phần nhóm & tính
"""

PHEP_TINH = {
    "Trung bình": "mean",
    "Trung vị": "median",
    "Tổng": "sum",
    "Đếm số căn": "count",
    "Nhỏ nhất": "min",
    "Lớn nhất": "max",
}


def sap_xep(df, cot, tang_dan=True):
    """Sắp xếp bảng theo cột, tăng hoặc giảm dần."""
    return df.sort_values(by=cot, ascending=tang_dan)


def nhom_va_tinh(df, cot_nhom, cot_tinh, phep):
    """Gom nhóm theo cot_nhom, áp phép tính (tên tiếng Việt) lên cot_tinh, xếp giảm dần."""
    ten_cot_ket_qua = f"{phep} {cot_tinh}"
    return (df.groupby(cot_nhom, observed=True)[cot_tinh]
              .agg(PHEP_TINH[phep]).round(2)
              .sort_values(ascending=False)
              .reset_index(name=ten_cot_ket_qua))


def lay_top(df, cot, n, lon_nhat=True):
    """Lấy n dòng có giá trị cột lớn nhất (hoặc nhỏ nhất)."""
    return df.nlargest(n, cot) if lon_nhat else df.nsmallest(n, cot)
