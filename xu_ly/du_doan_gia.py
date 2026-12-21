"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : xu_ly/du_doan_gia.py
Nhiệm vụ  : Dự đoán giá đất / m² sắp tới của từng quận (phần mở rộng thêm của nhóm).

Ý tưởng (cố ý làm ĐƠN GIẢN, nhóm không chuyên về định giá bất động sản):
    1. Giá hiện tại của 1 quận = TRUNG VỊ giá/m² các căn trong quận đó.
       Dùng trung vị chứ không dùng trung bình vì vài căn rất đắt sẽ kéo trung bình lên.
    2. Giả định giá nhà tăng đúng bằng mức đồng tiền Việt mất giá mỗi năm (lạm phát).
    3. Giá sau n năm = giá hiện tại x (1 + tỷ lệ)^n   (tăng kiểu lãi kép)

    Ví dụ: 150 triệu/m², lạm phát 4,57%/năm -> sau 3 năm: 150 x 1,0457^3 = 171,5 triệu/m²

Biến:
    TY_LE  -> Tỷ lệ mất giá tiền Việt (%/năm) = CPI bình quân 10 tháng năm 2026 (Cục Thống kê)

Các hàm trong file:
    gia_m2_theo_quan(df)   -> Trung vị giá/m² của từng quận
    du_bao(gia, so_nam)    -> Giá sau so_nam năm, mỗi năm tăng TY_LE %
"""
TY_LE = 4.57          # %/năm


# Người làm: Bảo | Dùng bởi: Bảo (tab_du_doan.py)
def gia_m2_theo_quan(df):
    """Trung vị giá/m² (triệu) của từng quận, xếp từ đắt đến rẻ."""
    return df.groupby("Quan")["GiaM2"].median().sort_values(ascending=False)


# Người làm: Bảo | Dùng bởi: Bảo (tab_du_doan.py)
def du_bao(gia, so_nam):
    """Giá sau so_nam năm, mỗi năm tăng TY_LE % (lãi kép)."""
    return gia * (1 + TY_LE / 100) ** so_nam
