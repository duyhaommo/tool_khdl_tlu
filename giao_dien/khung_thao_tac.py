"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/khung_thao_tac.py
Nhiệm vụ  : Khung "Thao tác" trong tab Dữ liệu: sắp xếp, nhóm & tính, top N.
            Thao tác áp dụng lên CÁC CĂN ĐANG LỌC ở khung Tìm kiếm.
            Logic nằm ở xu_ly/thao_tac.py.

Các hàm trong file (thuộc class KhungThaoTac):
    __init__(khi_thao_tac) -> Tạo 3 nhóm ô chọn + nút.
                              khi_thao_tac(ham, mo_ta) là hàm của tab Dữ liệu:
                              nhận 1 hàm biến đổi bảng và câu mô tả để hiện kết quả
    sap_xep()              -> Gửi yêu cầu sắp xếp
    nhom_va_tinh()         -> Gửi yêu cầu gom nhóm và tính
    lay_top()              -> Gửi yêu cầu lấy N căn lớn / nhỏ nhất
    cap_nhat_cot(df)       -> Nạp lại danh sách cột theo dữ liệu hiện tại
"""
from PyQt6.QtWidgets import (QComboBox, QGroupBox, QHBoxLayout, QLabel, QPushButton, QSpinBox,
                             QVBoxLayout)

from xu_ly import thao_tac

COT_NHOM = ["Quan", "LoaiHinh", "PhanKhuc", "KhuVuc", "SoPhongNgu", "SoTang"]


class KhungThaoTac(QGroupBox):
    def __init__(self, khi_thao_tac):
        super().__init__("Thao tác trên các căn đang lọc")
        self.khi_thao_tac = khi_thao_tac

        # Sắp xếp
        self.o_cot_sap_xep = QComboBox()
        self.o_chieu = QComboBox()
        self.o_chieu.addItems(["Giảm dần", "Tăng dần"])
        nut_sx = QPushButton("Sắp xếp")
        nut_sx.clicked.connect(self.sap_xep)

        # Nhóm & tính
        self.o_cot_nhom = QComboBox()
        self.o_phep = QComboBox()
        self.o_phep.addItems(thao_tac.PHEP_TINH.keys())
        self.o_cot_tinh = QComboBox()
        nut_nhom = QPushButton("Tính")
        nut_nhom.clicked.connect(self.nhom_va_tinh)

        # Top N
        self.o_n = QSpinBox()
        self.o_n.setRange(1, 1000)
        self.o_n.setValue(10)
        self.o_cot_top = QComboBox()
        self.o_lon_nho = QComboBox()
        self.o_lon_nho.addItems(["Lớn nhất", "Nhỏ nhất"])
        nut_top = QPushButton("Lấy")
        nut_top.clicked.connect(self.lay_top)

        # Dòng 1: Sắp xếp + Top N        Dòng 2: Nhóm & tính
        hang_1 = QHBoxLayout()
        for w in (QLabel("Sắp xếp theo"), self.o_cot_sap_xep, self.o_chieu, nut_sx,
                  QLabel("     Top"), self.o_n, QLabel("căn có"), self.o_cot_top,
                  self.o_lon_nho, nut_top):
            hang_1.addWidget(w)
        hang_1.addStretch()
        hang_2 = QHBoxLayout()
        for w in (QLabel("Nhóm theo"), self.o_cot_nhom, QLabel("rồi tính"), self.o_phep,
                  QLabel("của"), self.o_cot_tinh, nut_nhom):
            hang_2.addWidget(w)
        hang_2.addStretch()

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang_1)
        bo_cuc.addLayout(hang_2)

    def sap_xep(self):
        """Sắp xếp các căn đang lọc."""
        cot = self.o_cot_sap_xep.currentText()
        tang = self.o_chieu.currentText() == "Tăng dần"
        self.khi_thao_tac(lambda df: thao_tac.sap_xep(df, cot, tang),
                          f"Sắp xếp theo {cot} ({self.o_chieu.currentText().lower()})")

    def nhom_va_tinh(self):
        """Gom nhóm các căn đang lọc và tính."""
        cot_nhom = self.o_cot_nhom.currentText()
        cot_tinh = self.o_cot_tinh.currentText()
        phep = self.o_phep.currentText()
        self.khi_thao_tac(lambda df: thao_tac.nhom_va_tinh(df, cot_nhom, cot_tinh, phep),
                          f"{phep} {cot_tinh} theo {cot_nhom}")

    def lay_top(self):
        """Lấy N căn lớn / nhỏ nhất trong các căn đang lọc."""
        cot = self.o_cot_top.currentText()
        lon = self.o_lon_nho.currentText() == "Lớn nhất"
        n = self.o_n.value()
        self.khi_thao_tac(lambda df: thao_tac.lay_top(df, cot, n, lon),
                          f"Top {n} căn có {cot} {self.o_lon_nho.currentText().lower()}")

    def cap_nhat_cot(self, df):
        """Nạp lại danh sách cột; lần đầu chọn sẵn cột Giá."""
        cot_so = list(df.select_dtypes("number").columns)
        cot_nhom = [c for c in COT_NHOM if c in df.columns]
        for o, ds in ((self.o_cot_sap_xep, list(df.columns)), (self.o_cot_tinh, cot_so),
                      (self.o_cot_top, cot_so), (self.o_cot_nhom, cot_nhom)):
            dang_chon = o.currentText()
            o.clear()
            o.addItems(ds)
            if dang_chon in ds:
                o.setCurrentText(dang_chon)
            elif "Gia" in ds:
                o.setCurrentText("Gia")
