"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/thong_ke.py
Nhiệm vụ  : Thống kê, phân tích dữ liệu (giai đoạn Giữa).
            Tính các con số tổng hợp trên những nhóm đã chia ở phan_loai.py,
            và rút ra nhận xét bằng lời từ các con số đó.

Các hàm trong file:
    gia_tb_theo_quan(df)     -> Giá trung bình / m² của từng quận, xếp giảm dần
    dem_theo_phan_khuc(df)   -> Số căn và tỷ lệ % của mỗi phân khúc giá
    gia_theo_loai_hinh(df)   -> Giá trung bình, trung vị, thấp nhất, cao nhất theo loại hình
    gia_theo_dien_tich(df)   -> Giá và giá / m² theo nhóm diện tích
    gia_theo_tuoi_nha(df)    -> Giá / m² theo nhóm tuổi nhà (nhà mới hay cũ đắt hơn)
    gia_theo_tien_ich(df)    -> Giá / m² theo số tiện ích quanh nhà (0–5)
    tuong_quan(df)           -> Ma trận tương quan giữa các cột số
    nhan_xet(df)             -> Danh sách câu nhận xét rút ra từ các bảng trên

Biến:
    DANH_SACH_THONG_KE       -> Từ điển {tên hiển thị: hàm}, app dùng để tạo ô chọn bảng
"""
import pandas as pd

MOC_DIEN_TICH = [0, 50, 65, 85, float("inf")]               # đơn vị: m²
NHAN_DIEN_TICH = ["Đến 50 m²", "51–65 m²", "66–85 m²", "Trên 85 m²"]


# Người làm: Dân | Dùng bởi: Dân (truc_quan_hoa.py)
def gia_tb_theo_quan(df):
    """Giá trung bình / m² theo quận, xếp từ đắt đến rẻ."""
    return (df.groupby("Quan")["GiaM2"].mean()
              .sort_values(ascending=False).round(1)
              .reset_index(name="GiaM2_TB"))


# Người làm: Dân | Chỉ dùng trong file này
def dem_theo_phan_khuc(df):
    """Số căn và tỷ lệ % của mỗi phân khúc giá."""
    so_can = df["PhanKhuc"].value_counts(sort=False)
    return pd.DataFrame({"SoCan": so_can,
                         "TyLe_%": (so_can / so_can.sum() * 100).round(1)}).reset_index()


# Người làm: Dân | Chỉ dùng trong file này
def gia_theo_loai_hinh(df):
    """Giá (tỷ) trung bình, trung vị, thấp nhất, cao nhất và số căn theo loại hình."""
    return (df.groupby("LoaiHinh")["Gia"]
              .agg(SoCan="count", TrungBinh="mean", TrungVi="median", ThapNhat="min", CaoNhat="max")
              .round(2).reset_index())


# Người làm: Dân | Chỉ dùng trong file này
def gia_theo_dien_tich(df):
    """Số căn, giá (tỷ) và giá / m² (triệu) trung bình theo nhóm diện tích."""
    nhom = pd.cut(df["DienTich"], bins=MOC_DIEN_TICH, labels=NHAN_DIEN_TICH)
    return (df.groupby(nhom, observed=True)
              .agg(SoCan=("Gia", "count"), GiaTB=("Gia", "mean"), GiaM2_TB=("GiaM2", "mean"))
              .round(2).reset_index(names="DienTich"))


# Người làm: Dân | Dùng bởi: Dân (truc_quan_hoa.py)
def gia_theo_tuoi_nha(df):
    """Số căn, giá / m² trung bình và trung vị theo nhóm tuổi nhà."""
    return (df.groupby("NhomTuoi", observed=False)["GiaM2"]
              .agg(SoCan="count", GiaM2_TB="mean", GiaM2_TrungVi="median")
              .round(1).reset_index())


# Người làm: Dân | Chỉ dùng trong file này
def gia_theo_tien_ich(df):
    """Số căn, giá / m² trung bình và trung vị theo số tiện ích quanh nhà."""
    return (df.groupby("SoTienIch")["GiaM2"]
              .agg(SoCan="count", GiaM2_TB="mean", GiaM2_TrungVi="median")
              .round(1).reset_index())


# Người làm: Dân | Dùng bởi: Dân (truc_quan_hoa.py)
def tuong_quan(df):
    """Ma trận tương quan giữa các cột số."""
    cot = ["DienTich", "SoPhongNgu", "SoTang", "TuoiNha", "SoTienIch", "Gia", "GiaM2"]
    return df[cot].corr().round(2)


# Người làm: Dân | Dùng bởi: Dân (tab_thong_ke.py)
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

    tuoi = gia_theo_tuoi_nha(df).query("SoCan > 0")
    moi, cu = tuoi.iloc[0], tuoi.iloc[-1]
    cau.append(f"Theo tuổi nhà, nhóm {moi['NhomTuoi']} có giá/m² trung vị {moi['GiaM2_TrungVi']} triệu, "
               f"nhóm {cu['NhomTuoi']} là {cu['GiaM2_TrungVi']} triệu "
               f"(tương quan tuổi nhà - giá/m²: {tuong_quan(df).loc['TuoiNha', 'GiaM2']}).")

    tien_ich = gia_theo_tien_ich(df).query("SoCan > 0")
    it, nhieu = tien_ich.iloc[0], tien_ich.iloc[-1]
    cau.append(f"Căn có {int(it['SoTienIch'])} tiện ích quanh nhà có giá/m² trung vị {it['GiaM2_TrungVi']} triệu, "
               f"căn có {int(nhieu['SoTienIch'])} tiện ích là {nhieu['GiaM2_TrungVi']} triệu "
               f"(tương quan số tiện ích - giá/m²: {tuong_quan(df).loc['SoTienIch', 'GiaM2']}).")
    return cau


DANH_SACH_THONG_KE = {
    "Giá / m² trung bình theo quận": gia_tb_theo_quan,
    "Số căn theo phân khúc giá": dem_theo_phan_khuc,
    "Giá theo loại hình": gia_theo_loai_hinh,
    "Giá theo diện tích": gia_theo_dien_tich,
    "Giá / m² theo tuổi nhà": gia_theo_tuoi_nha,
    "Giá / m² theo số tiện ích": gia_theo_tien_ich,
    "Tương quan giữa các cột số": lambda df: tuong_quan(df).reset_index(names="Cot"),
}
