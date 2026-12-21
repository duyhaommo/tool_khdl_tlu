"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : giao_dien/tab_du_doan.py
Nhiệm vụ  : Tab con "Dự đoán giá" (nằm trong tab 4 Phân tích và Dự đoán).
            Giá/m² sau n năm = trung vị giá/m² hiện tại của quận x (1 + lạm phát)^n.
            Công thức ở xu_ly/du_doan_gia.py; tab này chỉ nhận ô nhập và hiện kết quả.

Các hàm trong file (thuộc class TabDuDoan):
    __init__()   -> Tạo hàng ô nhập (quận, số năm, diện tích, nút), nhãn kết quả, bảng mọi quận
    du_doan()    -> Tính cho quận đang chọn + vẽ bảng dự đoán của mọi quận
    lam_moi()    -> Nạp lại danh sách quận rồi tính lại
"""
import pandas as pd
from PyQt6.QtWidgets import (QComboBox, QHBoxLayout, QLabel, QPushButton, QSpinBox, QVBoxLayout,
                             QWidget)

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import du_doan_gia


# Người làm: Bảo | Dùng bởi: Hảo (tab_phan_tich.py)
class TabDuDoan(QWidget):
    def __init__(self):
        super().__init__()
        self.o_quan = QComboBox()
        self.o_so_nam = QSpinBox()
        self.o_so_nam.setRange(1, 10)
        self.o_so_nam.setSuffix(" năm")
        self.o_dien_tich = QSpinBox()
        self.o_dien_tich.setRange(10, 1000)
        self.o_dien_tich.setValue(60)
        self.o_dien_tich.setSuffix(" m²")
        nut = QPushButton("Dự đoán")
        nut.clicked.connect(self.du_doan)

        # Hàng trên: ô nhập + nút
        hang = QHBoxLayout()
        for w in (QLabel("Quận"), self.o_quan, QLabel("Sau"), self.o_so_nam,
                  QLabel("Diện tích"), self.o_dien_tich, nut):
            hang.addWidget(w)
        hang.addStretch()

        # Kết quả cho quận đang chọn + bảng mọi quận
        self.nhan_ket_qua = QLabel(f"Giá/m² hiện tại = trung vị giá/m² các căn trong quận; "
                                   f"mỗi năm tăng {du_doan_gia.TY_LE}% (lạm phát).")
        self.nhan_ket_qua.setStyleSheet("font-size: 16px;")
        self.bang = tien_ich.tao_bang()

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang)
        bo_cuc.addWidget(self.nhan_ket_qua)
        bo_cuc.addWidget(self.bang, 1)

    # Người làm: Bảo | Chỉ dùng trong file này
    def du_doan(self):
        """Tính cho quận đang chọn và vẽ bảng dự đoán của mọi quận."""
        if not tien_ich.can_du_lieu(self, can_lam_sach=True):
            return
        so_nam = self.o_so_nam.value()
        gia_m2 = du_doan_gia.gia_m2_theo_quan(du_lieu_chung.df)

        # Bảng mọi quận: giá/m² hiện tại và sau n năm
        bang = pd.DataFrame({"Hiện tại (triệu/m²)": gia_m2,
                             f"Sau {so_nam} năm (triệu/m²)": du_doan_gia.du_bao(gia_m2, so_nam)})
        tien_ich.hien_bang(self.bang, bang.round(1).reset_index())

        # Kết quả cho quận đang chọn
        quan, dt = self.o_quan.currentText(), self.o_dien_tich.value()
        nay, sau = gia_m2[quan], du_doan_gia.du_bao(gia_m2[quan], so_nam)
        self.nhan_ket_qua.setText(
            f"<b>{quan}</b>: {nay:.1f} → <b>{sau:.1f}</b> triệu/m² sau {so_nam} năm<br>"
            f"Căn {dt} m²: {nay * dt / 1000:.2f} → <b>{sau * dt / 1000:.2f}</b> tỷ")

    # Người làm: Bảo | Dùng bởi: Hảo (tab_phan_tich.py)
    def lam_moi(self):
        """Nạp lại danh sách quận (giữ quận đang chọn) rồi tính lại."""
        df = du_lieu_chung.df
        if df is None or not du_lieu_chung.da_lam_sach:
            return
        dang_chon = self.o_quan.currentText()
        self.o_quan.clear()
        self.o_quan.addItems(sorted(df["Quan"].unique()))
        self.o_quan.setCurrentText(dang_chon)
        self.du_doan()
