"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_thong_ke.py
Nhiệm vụ  : Tab con "Thống kê" (nằm trong tab 4 Phân tích & Dự đoán) - hiện các bảng thống kê và nhận xét phân tích.
            Các hàm tính do Người C viết ở xu_ly/thong_ke.py; tab này chỉ hiển thị.

Các hàm trong file (thuộc class TabThongKe):
    __init__()       -> Tạo ô chọn bảng, bảng kết quả, khung nhận xét, nút Xuất
    hien_thong_ke()  -> Tính bảng đang chọn và hiện lên
    xuat_bang()      -> Ghi bảng thống kê đang xem ra .csv / .xlsx
    lam_moi()        -> Tính lại bảng + nhận xét theo dữ liệu mới nhất
"""
import os

from PyQt6.QtWidgets import (QComboBox, QFileDialog, QGroupBox, QHBoxLayout, QLabel,
                             QPushButton, QTextEdit, QVBoxLayout, QWidget)

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import dau_vao
from xu_ly.thong_ke import DANH_SACH_THONG_KE, nhan_xet


class TabThongKe(QWidget):
    def __init__(self):
        super().__init__()
        self.bang_dang_xem = None

        self.o_chon = QComboBox()
        self.o_chon.addItems(DANH_SACH_THONG_KE.keys())
        self.o_chon.currentIndexChanged.connect(self.hien_thong_ke)
        nut_xuat = QPushButton("Xuất bảng này")
        nut_xuat.clicked.connect(self.xuat_bang)

        hang = QHBoxLayout()
        hang.addWidget(QLabel("Bảng thống kê:"))
        hang.addWidget(self.o_chon, 1)
        hang.addWidget(nut_xuat)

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

    def hien_thong_ke(self):
        """Tính bảng thống kê đang chọn và hiện lên."""
        if du_lieu_chung.df is None or not du_lieu_chung.da_lam_sach:
            return
        ham = DANH_SACH_THONG_KE[self.o_chon.currentText()]
        self.bang_dang_xem = ham(du_lieu_chung.df)
        tien_ich.hien_bang(self.bang, self.bang_dang_xem)

    def xuat_bang(self):
        """Ghi bảng thống kê đang xem ra file."""
        if self.bang_dang_xem is None:
            tien_ich.bao_loi(self, "Chưa có bảng thống kê để xuất.")
            return
        duong_dan, _ = QFileDialog.getSaveFileName(
            self, "Lưu bảng thống kê", os.path.join(du_lieu_chung.THU_MUC_RA, "thong_ke.csv"),
            "CSV (*.csv);;Excel (*.xlsx)")
        if duong_dan:
            dau_vao.ghi_file(self.bang_dang_xem, duong_dan)
            tien_ich.thong_bao(self, f"Đã lưu: {duong_dan}")

    def lam_moi(self):
        """Tính lại bảng và nhận xét; nhắc làm sạch nếu chưa làm."""
        if du_lieu_chung.df is None or not du_lieu_chung.da_lam_sach:
            self.o_nhan_xet.setPlainText("Chưa có dữ liệu. Hãy mở file ở tab Dữ liệu.")
            tien_ich.hien_bang(self.bang, None)
            return
        self.hien_thong_ke()
        self.o_nhan_xet.setPlainText("\n".join("• " + c for c in nhan_xet(du_lieu_chung.df)))
