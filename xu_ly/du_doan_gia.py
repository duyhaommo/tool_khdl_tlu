"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : xu_ly/du_doan_gia.py
Nhiệm vụ  : Dự đoán giá đất / m² sắp tới của từng quận (giai đoạn Đầu cuối).

Ý tưởng (cố ý làm ĐƠN GIẢN, nhóm không chuyên về định giá bất động sản):
    1. Giá hiện tại của 1 quận = TRUNG VỊ giá/m² của các căn trong quận đó.
       Không xét vị trí đẹp hay xấu, mặt đường hay trong ngõ.
       Dùng trung vị chứ không dùng trung bình vì vài căn rất đắt sẽ kéo trung bình lên.
       Có thể chọn chỉ tính 1 loại hình (chung cư / nhà riêng / nhà mặt phố) để không bị lẫn:
       vd quận nhiều chung cư (rẻ) sẽ có trung vị thấp hơn thực tế nếu tính chung mọi loại.
    2. Giả định giá nhà tăng đúng bằng mức đồng tiền Việt mất giá mỗi năm (lạm phát).
    3. Giá sau n năm = giá hiện tại x (1 + tỷ lệ)^n
       (tăng kiểu lãi kép: năm sau tăng tiếp trên giá của năm trước, không phải trên giá gốc)

    Ví dụ: 150 triệu/m², lạm phát 4,57%/năm
        sau 1 năm: 150 x 1,0457    = 156,9 triệu/m²
        sau 3 năm: 150 x 1,0457^3  = 171,5 triệu/m²

Biến:
    TY_LE_MAC_DINH  -> Tỷ lệ mất giá mặc định (%/năm) = CPI bình quân 10 tháng năm 2026
                       so với cùng kỳ, theo Cục Thống kê (nso.gov.vn). Người dùng sửa được trong app.

Các hàm trong file:
    loc_loai_hinh(df, loai_hinh)                 -> Giữ 1 loại hình ("Tất cả" thì giữ nguyên)
    gia_m2_hien_tai(df, loai_hinh)               -> Trung vị giá/m² và số căn của từng quận
    du_bao(gia, ty_le, so_nam)                   -> Công thức giá x (1 + tỷ lệ)^số năm
    bang_du_bao(df, ty_le, so_nam, loai_hinh)    -> Bảng giá/m² hiện tại và từng năm tới, mọi quận
    du_doan_mot_quan(df, quan, dien_tich, ty_le, so_nam, loai_hinh)
                                                 -> Giá/m² và giá cả căn, hiện tại và sau n năm
                                                    (None nếu quận không có căn nào thuộc loại hình đó)
"""
from datetime import date

import pandas as pd

TY_LE_MAC_DINH = 4.57          # %/năm


def loc_loai_hinh(df, loai_hinh="Tất cả"):
    """Chỉ giữ các căn thuộc loại hình được chọn."""
    if loai_hinh == "Tất cả":
        return df
    return df[df["LoaiHinh"] == loai_hinh]


def gia_m2_hien_tai(df, loai_hinh="Tất cả"):
    """Trung vị giá/m² (triệu) và số căn của từng quận, xếp từ đắt đến rẻ."""
    df = loc_loai_hinh(df, loai_hinh)
    return (df.groupby("Quan")["GiaM2"].agg(SoCan="count", GiaM2_HienTai="median")
              .sort_values("GiaM2_HienTai", ascending=False))


def du_bao(gia, ty_le, so_nam):
    """Giá sau so_nam năm, tăng ty_le % mỗi năm (lãi kép)."""
    return gia * (1 + ty_le / 100) ** so_nam


def bang_du_bao(df, ty_le, so_nam, loai_hinh="Tất cả"):
    """Bảng: mỗi quận 1 dòng, cột giá/m² hiện tại và giá/m² dự đoán từng năm tới."""
    bang = gia_m2_hien_tai(df, loai_hinh)
    nam_nay = date.today().year
    for n in range(1, so_nam + 1):
        bang[f"Năm {nam_nay + n}"] = du_bao(bang["GiaM2_HienTai"], ty_le, n)
    return bang.round(1).reset_index()


def du_doan_mot_quan(df, quan, dien_tich, ty_le, so_nam, loai_hinh="Tất cả"):
    """Kết quả cho 1 quận: giá/m² (triệu) và giá cả căn (tỷ), hiện tại và sau so_nam năm."""
    bang = gia_m2_hien_tai(df, loai_hinh)
    if quan not in bang.index:
        return None                       # quận này không có căn nào thuộc loại hình đã chọn
    gia_m2 = float(bang.loc[quan, "GiaM2_HienTai"])
    gia_m2_sau = du_bao(gia_m2, ty_le, so_nam)
    return {
        "SoCan": int(bang.loc[quan, "SoCan"]),
        "GiaM2_HienTai": round(gia_m2, 1),
        "GiaM2_DuBao": round(gia_m2_sau, 1),
        "Gia_HienTai": round(gia_m2 * dien_tich / 1000, 2),       # triệu -> tỷ
        "Gia_DuBao": round(gia_m2_sau * dien_tich / 1000, 2),
        "NamDuBao": date.today().year + so_nam,
    }


# Chạy thử riêng file này: python -m xu_ly.du_doan_gia
if __name__ == "__main__":
    from xu_ly.dau_vao import doc_file
    from xu_ly.lam_sach import lam_sach
    bang = lam_sach(doc_file("du_lieu/gia_nha_ha_noi.csv"))
    pd.set_option("display.width", 120)
    print(bang_du_bao(bang, TY_LE_MAC_DINH, 3))
    print(bang_du_bao(bang, TY_LE_MAC_DINH, 1, "Nhà Riêng"))
    print(du_doan_mot_quan(bang, "Cầu Giấy", 60, TY_LE_MAC_DINH, 1, "Chung Cư"))
