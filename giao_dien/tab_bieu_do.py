"""
Người làm : Người C (Đỗ Văn Dân)
File      : giao_dien/tab_bieu_do.py
Nhiệm vụ  : Tab con "Biểu đồ" (nằm trong tab 4 Phân tích & Dự đoán) - hiện các biểu đồ ngay trong app.
            Các hàm vẽ do Người C viết ở xu_ly/truc_quan_hoa.py; tab này chỉ nhúng vào.

Các hàm trong file (thuộc class TabBieuDo):
    __init__()   -> Tạo ô chọn biểu đồ, nút Vẽ, vùng vẽ matplotlib + thanh công cụ zoom/lưu ảnh
    ve()         -> Xoá hình cũ, gọi hàm vẽ tương ứng trong DANH_SACH_BIEU_DO
    lam_moi()    -> Vẽ lại khi chuyển sang tab (nếu dữ liệu đã làm sạch)
"""
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PyQt6.QtWidgets import QComboBox, QHBoxLayout, QPushButton, QVBoxLayout, QWidget

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly.truc_quan_hoa import DANH_SACH_BIEU_DO


# Người làm: Dân | Dùng bởi: Hảo (tab_phan_tich.py)
class TabBieuDo(QWidget):
    def __init__(self):
        super().__init__()
        self.o_chon = QComboBox()
        self.o_chon.addItems(DANH_SACH_BIEU_DO.keys())
        self.o_chon.currentIndexChanged.connect(self.ve)   # đổi lựa chọn là vẽ luôn
        nut_ve = QPushButton("Vẽ")
        nut_ve.clicked.connect(self.ve)

        hang = QHBoxLayout()
        hang.addWidget(self.o_chon, 1)
        hang.addWidget(nut_ve)

        self.hinh = Figure(figsize=(8, 5))
        self.vung_ve = FigureCanvasQTAgg(self.hinh)

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang)
        bo_cuc.addWidget(NavigationToolbar2QT(self.vung_ve, self))
        bo_cuc.addWidget(self.vung_ve)

    # Người làm: Dân | Chỉ dùng trong file này
    def ve(self):
        """Vẽ biểu đồ đang được chọn."""
        if not tien_ich.can_du_lieu(self, can_lam_sach=True):
            return
        self.hinh.clear()                       # xoá cả colorbar của heatmap cũ
        ax = self.hinh.add_subplot()
        ham_ve = DANH_SACH_BIEU_DO[self.o_chon.currentText()]
        ham_ve(ax, du_lieu_chung.df)
        self.hinh.tight_layout()
        self.vung_ve.draw()

    # Người làm: Dân | Dùng bởi: Hảo (tab_phan_tich.py)
    def lam_moi(self):
        """Tự vẽ lại khi chuyển sang tab, chỉ khi dữ liệu đã sạch (tránh hiện lỗi liên tục)."""
        if du_lieu_chung.df is not None and du_lieu_chung.da_lam_sach:
            self.ve()
