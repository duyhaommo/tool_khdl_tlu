"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_du_doan.py
Nhiệm vụ  : Tab con "Dự đoán giá" (nằm trong tab 4 Phân tích & Dự đoán).
            Dự đoán giá đất / m² sắp tới của từng quận = trung vị giá/m² hiện tại x (1 + lạm phát)^số năm.
            Công thức do Người D viết ở xu_ly/du_doan_gia.py; tab này chỉ nhận ô nhập và hiện kết quả.

Các hàm trong file (thuộc class TabDuDoan):
    __init__()   -> Tạo form (quận, loại hình, tỷ lệ mất giá, số năm, diện tích), khung kết quả,
                    bảng mọi quận
    du_doan()    -> Tính cho quận đang chọn + vẽ lại bảng dự đoán của mọi quận
    lam_moi()    -> Nạp lại danh sách quận, loại hình rồi tính lại
"""
from PyQt6.QtWidgets import (QComboBox, QDoubleSpinBox, QFormLayout, QGroupBox, QHBoxLayout,
                             QLabel, QPushButton, QSpinBox, QVBoxLayout, QWidget)

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import du_doan_gia


class TabDuDoan(QWidget):
    def __init__(self):
        super().__init__()
        # Form nhập
        self.o_quan = QComboBox()
        self.o_loai = QComboBox()
        self.o_loai.setToolTip("Chỉ tính các căn cùng loại hình để giá không bị lẫn "
                               "(chung cư rẻ hơn nhà riêng, nhà mặt phố nhiều).")
        self.o_ty_le = QDoubleSpinBox()
        self.o_ty_le.setRange(-20, 50)
        self.o_ty_le.setDecimals(2)
        self.o_ty_le.setValue(du_doan_gia.TY_LE_MAC_DINH)
        self.o_ty_le.setSuffix(" % / năm")
        self.o_ty_le.setToolTip("Mặc định: CPI bình quân 10 tháng 2026 tăng 4,57% (Cục Thống kê)")
        self.o_so_nam = QSpinBox()
        self.o_so_nam.setRange(1, 10)
        self.o_so_nam.setValue(1)
        self.o_so_nam.setSuffix(" năm")
        self.o_dien_tich = QDoubleSpinBox()
        self.o_dien_tich.setRange(10, 1000)
        self.o_dien_tich.setValue(60)
        self.o_dien_tich.setSuffix(" m²")

        form = QFormLayout()
        form.addRow("Quận", self.o_quan)
        form.addRow("Loại hình nhà", self.o_loai)
        form.addRow("Tỷ lệ mất giá tiền Việt", self.o_ty_le)
        form.addRow("Dự đoán sau", self.o_so_nam)
        form.addRow("Diện tích căn (để tính giá cả căn)", self.o_dien_tich)
        nut = QPushButton("Dự đoán")
        nut.clicked.connect(self.du_doan)
        form.addRow(nut)
        khung_form = QGroupBox("Thông tin dự đoán")
        khung_form.setLayout(form)
        khung_form.setFixedWidth(400)

        # Kết quả cho quận đang chọn
        self.nhan_ket_qua = QLabel("")
        self.nhan_ket_qua.setWordWrap(True)
        self.nhan_ket_qua.setStyleSheet("font-size: 16px;")
        cach_tinh = QLabel("<small><b>Cách tính:</b> giá/m² hiện tại = trung vị giá/m² các căn "
                           "trong quận (không xét vị trí đẹp / xấu).<br>"
                           "Giá sau n năm = giá hiện tại × (1 + tỷ lệ mất giá)<sup>n</sup>, "
                           "giả định giá nhà tăng bằng mức đồng tiền mất giá.</small>")
        cach_tinh.setWordWrap(True)
        khung_kq = QGroupBox("Kết quả")
        bo_cuc_kq = QVBoxLayout(khung_kq)
        bo_cuc_kq.addWidget(self.nhan_ket_qua)
        bo_cuc_kq.addWidget(cach_tinh)
        bo_cuc_kq.addStretch()

        hang_tren = QHBoxLayout()
        hang_tren.addWidget(khung_form)
        hang_tren.addWidget(khung_kq, 1)

        # Bảng mọi quận
        self.bang = tien_ich.tao_bang()
        khung_bang = QGroupBox("Giá/m² (triệu đồng) hiện tại và dự đoán của tất cả các quận")
        bo_cuc_bang = QVBoxLayout(khung_bang)
        bo_cuc_bang.addWidget(self.bang)

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang_tren)
        bo_cuc.addWidget(khung_bang, 1)

    def du_doan(self):
        """Tính cho quận đang chọn và cập nhật bảng mọi quận."""
        if not tien_ich.can_du_lieu(self, can_lam_sach=True):
            return
        df = du_lieu_chung.df
        ty_le = self.o_ty_le.value()
        so_nam = self.o_so_nam.value()
        quan = self.o_quan.currentText()
        loai = self.o_loai.currentText()
        ten_loai = "mọi loại hình" if loai == "Tất cả" else loai

        tien_ich.hien_bang(self.bang, du_doan_gia.bang_du_bao(df, ty_le, so_nam, loai))
        kq = du_doan_gia.du_doan_mot_quan(df, quan, self.o_dien_tich.value(), ty_le, so_nam, loai)
        if kq is None:
            self.nhan_ket_qua.setText(f"<b>{quan}</b> chưa có căn <b>{ten_loai}</b> nào trong dữ liệu.")
            return
        self.nhan_ket_qua.setText(
            f"<b>{quan}</b> · {ten_loai} (tính từ {kq['SoCan']} căn)<br>"
            f"Giá/m² hiện tại: <b>{kq['GiaM2_HienTai']} triệu</b>  →  "
            f"năm {kq['NamDuBao']}: <b>{kq['GiaM2_DuBao']} triệu</b><br>"
            f"Căn {self.o_dien_tich.value():g} m²: {kq['Gia_HienTai']} tỷ  →  "
            f"<b>{kq['Gia_DuBao']} tỷ</b>")

    def lam_moi(self):
        """Nạp lại danh sách quận (giữ quận đang chọn) rồi tính lại."""
        df = du_lieu_chung.df
        if df is None or not du_lieu_chung.da_lam_sach:
            return
        for o, ds in ((self.o_quan, sorted(df["Quan"].dropna().astype(str).unique())),
                      (self.o_loai, ["Tất cả"] + sorted(df["LoaiHinh"].dropna().astype(str).unique()))):
            dang_chon = o.currentText()
            o.clear()
            o.addItems(ds)
            if dang_chon in ds:
                o.setCurrentText(dang_chon)       # giữ lựa chọn cũ
        self.du_doan()
