"""
Người làm : Người C (Đỗ Văn Dân)
File      : giao_dien/tab_thong_ke.py
Nhiệm vụ  : Tab con "Thống kê" (nằm trong tab 4 Phân tích & Dự đoán) - hiện các bảng thống kê và nhận xét phân tích.
            Các hàm tính do Người C viết ở xu_ly/thong_ke.py; tab này chỉ hiển thị.

Các hàm trong file (thuộc class TabThongKe):
    __init__()       -> Tạo ô chọn bảng, bảng kết quả, khung nhận xét
    hien_thong_ke()  -> Tính bảng đang chọn và hiện lên
    lam_moi()        -> Tính lại bảng + nhận xét theo dữ liệu mới nhất
"""
from PyQt6.QtWidgets import (QComboBox, QGroupBox, QHBoxLayout, QLabel, QTextEdit, QVBoxLayout,
                             QWidget)

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly.thong_ke import DANH_SACH_THONG_KE, nhan_xet


# Người làm: Dân | Dùng bởi: Hảo (tab_phan_tich.py)
class TabThongKe(QWidget):
    def __init__(self):
        super().__init__()
        self.o_chon = QComboBox()
        self.o_chon.addItems(DANH_SACH_THONG_KE.keys())
        self.o_chon.currentIndexChanged.connect(self.hien_thong_ke)

        hang = QHBoxLayout()
        hang.addWidget(QLabel("Bảng thống kê:"))
        hang.addWidget(self.o_chon, 1)

        self.bang = tien_ich.tao_bang()

        self.o_nhan_xet = QTextEdit()
        self.o_nhan_xet.setReadOnly(True)
        khung_nx = QGroupBox("Nhận xét phân tích")
        bo_cuc_nx = QVBoxLayout(khung_nx)
        bo_cuc_nx.addWidget(self.o_nhan_xet)
        khung_nx.setMaximumHeight(220)

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang)
        bo_cuc.addWidget(self.bang, 1)
        bo_cuc.addWidget(khung_nx)

    # Người làm: Dân | Chỉ dùng trong file này
    def hien_thong_ke(self):
        """Tính bảng thống kê đang chọn và hiện lên."""
        if du_lieu_chung.df is None or not du_lieu_chung.da_lam_sach:
            return
        ham = DANH_SACH_THONG_KE[self.o_chon.currentText()]
        tien_ich.hien_bang(self.bang, ham(du_lieu_chung.df))

    # Người làm: Dân | Dùng bởi: Hảo (tab_phan_tich.py)
    def lam_moi(self):
        """Tính lại bảng và nhận xét; nhắc làm sạch nếu chưa làm."""
        if du_lieu_chung.df is None or not du_lieu_chung.da_lam_sach:
            self.o_nhan_xet.setPlainText("Chưa có dữ liệu. Hãy mở file ở tab Dữ liệu.")
            tien_ich.hien_bang(self.bang, None)
            return
        self.hien_thong_ke()
        self.o_nhan_xet.setPlainText("\n".join("• " + c for c in nhan_xet(du_lieu_chung.df)))
