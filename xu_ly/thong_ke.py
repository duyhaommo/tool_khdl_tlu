"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/thong_ke.py
Nhiệm vụ  : Thống kê, phân tích dữ liệu (giai đoạn Giữa).
            Tính các con số tổng hợp trên những nhóm đã chia ở phan_loai.py,
            và rút ra nhận xét bằng lời từ các con số đó.

Các hàm trong file:
    tong_quan(df)            -> Bảng mô tả các cột số (count, mean, min, max...)
    gia_tb_theo_quan(df)     -> Giá trung bình / m² của từng quận, xếp giảm dần
    dem_theo_phan_khuc(df)   -> Số căn và tỷ lệ % của mỗi phân khúc giá
    gia_theo_loai_hinh(df)   -> Giá trung bình, trung vị, thấp nhất, cao nhất theo loại hình
    gia_theo_khu_vuc(df)     -> So sánh khu Trung tâm và khu Mở rộng
    tuong_quan(df)           -> Ma trận tương quan giữa các cột số
    nhan_xet(df)             -> Danh sách câu nhận xét rút ra từ các bảng trên

Biến:
    DANH_SACH_THONG_KE       -> Từ điển {tên hiển thị: hàm}, app dùng để tạo ô chọn bảng
"""
import pandas as pd


def tong_quan(df):
    """Bảng mô tả các cột số, làm tròn 2 chữ số."""
    return df.describe().round(2).reset_index(names="ChiSo")


def gia_tb_theo_quan(df):
    """Giá trung bình / m² theo quận, xếp từ đắt đến rẻ."""
    return (df.groupby("Quan")["GiaM2"].mean()
              .sort_values(ascending=False).round(1)
              .reset_index(name="GiaM2_TB"))


def dem_theo_phan_khuc(df):
    """Số căn và tỷ lệ % của mỗi phân khúc giá."""
    so_can = df["PhanKhuc"].value_counts(sort=False)
    return pd.DataFrame({"SoCan": so_can,
                         "TyLe_%": (so_can / so_can.sum() * 100).round(1)}).reset_index()


def gia_theo_loai_hinh(df):
    """Giá (tỷ) trung bình, trung vị, thấp nhất, cao nhất và số căn theo loại hình."""
    return (df.groupby("LoaiHinh")["Gia"]
              .agg(SoCan="count", TrungBinh="mean", TrungVi="median", ThapNhat="min", CaoNhat="max")
              .round(2).reset_index())


def gia_theo_khu_vuc(df):
    """So sánh giá và giá / m² giữa khu Trung tâm và khu Mở rộng."""
    return (df.groupby("KhuVuc")
              .agg(SoCan=("Gia", "count"), GiaTB=("Gia", "mean"), GiaM2_TB=("GiaM2", "mean"))
              .round(2).reset_index())


def tuong_quan(df):
    """Ma trận tương quan giữa các cột số."""
    return df[["DienTich", "SoPhongNgu", "SoTang", "Gia", "GiaM2"]].corr().round(2)


def nhan_xet(df):
    """Rút ra các câu nhận xét chính từ dữ liệu (dùng cho phần phân tích trong app và báo cáo)."""
    cau = []
    theo_quan = gia_tb_theo_quan(df)
    dau, cuoi = theo_quan.iloc[0], theo_quan.iloc[-1]
    cau.append(f"Quận đắt nhất là {dau['Quan']} ({dau['GiaM2_TB']} triệu/m²), rẻ nhất là "
               f"{cuoi['Quan']} ({cuoi['GiaM2_TB']} triệu/m²), chênh nhau "
               f"{dau['GiaM2_TB'] / cuoi['GiaM2_TB']:.1f} lần.")

    phan_khuc = dem_theo_phan_khuc(df)
    pho_bien = phan_khuc.loc[phan_khuc["SoCan"].idxmax()]
    cau.append(f"Phân khúc phổ biến nhất là '{pho_bien['PhanKhuc']}' "
               f"với {pho_bien['SoCan']} căn ({pho_bien['TyLe_%']}%).")

    cau.append(f"Giá trung vị toàn thị trường là {df['Gia'].median():.2f} tỷ, "
               f"trung bình là {df['Gia'].mean():.2f} tỷ.")
    if df["Gia"].mean() > df["Gia"].median():
        cau.append("Giá trung bình cao hơn trung vị: có một số căn rất đắt kéo giá trung bình lên, "
                   "nên trung vị phản ánh mức giá 'phổ thông' sát hơn.")

    loai = gia_theo_loai_hinh(df).sort_values("TrungVi", ascending=False)
    cau.append(f"Theo loại hình, {loai.iloc[0]['LoaiHinh']} có giá trung vị cao nhất "
               f"({loai.iloc[0]['TrungVi']} tỷ), {loai.iloc[-1]['LoaiHinh']} thấp nhất "
               f"({loai.iloc[-1]['TrungVi']} tỷ).")

    tq = tuong_quan(df)["Gia"].drop(["Gia", "GiaM2"])
    manh_nhat = tq.abs().idxmax()
    cau.append(f"Trong các cột số, '{manh_nhat}' liên quan đến giá rõ nhất (hệ số tương quan {tq[manh_nhat]}).")
    return cau


DANH_SACH_THONG_KE = {
    "Tổng quan các cột số": tong_quan,
    "Giá / m² trung bình theo quận": gia_tb_theo_quan,
    "Số căn theo phân khúc giá": dem_theo_phan_khuc,
    "Giá theo loại hình": gia_theo_loai_hinh,
    "Trung tâm và Mở rộng": gia_theo_khu_vuc,
    "Tương quan giữa các cột số": lambda df: tuong_quan(df).reset_index(names="Cot"),
}


# Chạy thử riêng file này: python -m xu_ly.thong_ke
if __name__ == "__main__":
    from xu_ly.dau_vao import doc_file
    from xu_ly.lam_sach import lam_sach
    from xu_ly.phan_loai import phan_loai
    bang = phan_loai(lam_sach(doc_file("du_lieu/gia_nha_ha_noi.csv")))
    for ten, ham in DANH_SACH_THONG_KE.items():
        print(f"\n--- {ten} ---")
        print(ham(bang))
    print("\n--- Nhận xét ---")
    for c in nhan_xet(bang):
        print("-", c)
