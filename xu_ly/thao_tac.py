"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : xu_ly/thao_tac.py
Nhiệm vụ  : Logic THAO TÁC với dữ liệu: sắp xếp.
            Phần giao diện nằm ở giao_dien/khung_thao_tac.py.

Các hàm trong file:
    sap_xep(df, cot, tang_dan)   -> Sắp xếp bảng theo 1 cột
"""


# Người làm: Hưng | Dùng bởi: Hưng (khung_thao_tac.py)
def sap_xep(df, cot, tang_dan=True):
    """Sắp xếp bảng theo cột, tăng hoặc giảm dần."""
    return df.sort_values(by=cot, ascending=tang_dan)
