"""
Người làm : Người C (Đỗ Văn Dân)
File      : xu_ly/truc_quan_hoa.py
Nhiệm vụ  : Trực quan hoá dữ liệu (giai đoạn Giữa) - đề yêu cầu ít nhất 5 loại biểu đồ.

Mỗi hàm nhận (ax, df) và VẼ LÊN ax có sẵn, không gọi plt.show().
Nhờ vậy app nhúng được biểu đồ vào tab, và chạy riêng cũng xem được.

Các hàm trong file:
    ve_histogram(ax, df)   -> Phân bố giá nhà (giá phổ biến nằm ở khoảng nào)
    ve_cot(ax, df)         -> Giá trung bình / m² theo quận (quận nào đắt nhất)
    ve_scatter(ax, df)     -> Diện tích và giá, tô màu theo loại hình
    ve_tron(ax, df)        -> Tỷ lệ các phân khúc giá
    ve_box(ax, df)         -> Độ dao động giá / m² theo loại hình
    ve_heatmap(ax, df)     -> Tương quan giữa các cột số

Biến:
    DANH_SACH_BIEU_DO      -> Từ điển {tên hiển thị: hàm vẽ}, app dùng để tạo ô chọn
"""
import matplotlib.pyplot as plt

from xu_ly import thong_ke


def ve_histogram(ax, df):
    """Phân bố giá nhà (tỷ đồng)."""
    ax.hist(df["Gia"], bins=25, color="#4C78A8", edgecolor="white")
    ax.set_title("Phân bố giá nhà")
    ax.set_xlabel("Giá (tỷ đồng)")
    ax.set_ylabel("Số căn")


def ve_cot(ax, df):
    """Giá trung bình / m² theo quận, xếp giảm dần."""
    bang = thong_ke.gia_tb_theo_quan(df)
    ax.barh(bang["Quan"], bang["GiaM2_TB"], color="#4C78A8")
    ax.invert_yaxis()                      # quận đắt nhất nằm trên cùng
    ax.set_title("Giá trung bình theo quận")
    ax.set_xlabel("Triệu đồng / m²")


def ve_scatter(ax, df):
    """Diện tích và giá, mỗi loại hình một màu."""
    for loai, mau in zip(sorted(df["LoaiHinh"].unique()), ["#4C78A8", "#F58518", "#54A24B"]):
        nhom = df[df["LoaiHinh"] == loai]
        ax.scatter(nhom["DienTich"], nhom["Gia"], s=18, alpha=0.7, color=mau, label=loai)
    ax.set_title("Diện tích và giá")
    ax.set_xlabel("Diện tích (m²)")
    ax.set_ylabel("Giá (tỷ đồng)")
    ax.legend(title="Loại hình")


def ve_tron(ax, df):
    """Tỷ lệ % các phân khúc giá."""
    bang = thong_ke.dem_theo_phan_khuc(df)
    bang = bang[bang["SoCan"] > 0]
    ax.pie(bang["SoCan"], labels=bang["PhanKhuc"], autopct="%1.1f%%", startangle=90,
           colors=["#54A24B", "#4C78A8", "#F58518", "#E45756"][:len(bang)])
    ax.set_title("Tỷ lệ phân khúc giá")


def ve_box(ax, df):
    """Giá / m² theo loại hình: hộp càng dài thì giá càng dao động."""
    cac_loai = sorted(df["LoaiHinh"].unique())
    du_lieu = [df.loc[df["LoaiHinh"] == loai, "GiaM2"] for loai in cac_loai]
    ax.boxplot(du_lieu, tick_labels=cac_loai)
    ax.set_title("Giá / m² theo loại hình")
    ax.set_ylabel("Triệu đồng / m²")


def ve_heatmap(ax, df):
    """Ma trận tương quan, ghi số trong từng ô."""
    bang = thong_ke.tuong_quan(df)
    anh = ax.imshow(bang, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(bang)), bang.columns, rotation=30)
    ax.set_yticks(range(len(bang)), bang.index)
    for i in range(len(bang)):
        for j in range(len(bang)):
            ax.text(j, i, bang.iloc[i, j], ha="center", va="center", fontsize=8)
    ax.figure.colorbar(anh, ax=ax)
    ax.set_title("Tương quan giữa các cột số")


DANH_SACH_BIEU_DO = {
    "Histogram - Phân bố giá": ve_histogram,
    "Cột - Giá TB theo quận": ve_cot,
    "Scatter - Diện tích và giá": ve_scatter,
    "Tròn - Tỷ lệ phân khúc": ve_tron,
    "Box - Giá/m² theo loại hình": ve_box,
    "Heatmap - Tương quan": ve_heatmap,
}


# Chạy thử riêng file này: python -m xu_ly.truc_quan_hoa  (mở lần lượt 6 biểu đồ)
if __name__ == "__main__":
    from xu_ly.dau_vao import doc_file
    from xu_ly.lam_sach import lam_sach
    from xu_ly.phan_loai import phan_loai
    bang = phan_loai(lam_sach(doc_file("du_lieu/gia_nha_ha_noi.csv")))
    for ten, ham_ve in DANH_SACH_BIEU_DO.items():
        fig, ax = plt.subplots(figsize=(8, 5))
        ham_ve(ax, bang)
        fig.tight_layout()
        plt.show()
