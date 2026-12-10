"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/khung_tim_kiem.py
Nhiệm vụ  : Khung "Tìm kiếm & lọc" trong tab Dữ liệu. Logic lọc nằm ở xu_ly/tim_kiem.py.

Các hàm trong file (thuộc class KhungTimKiem):
    __init__(khi_loc)   -> Tạo ô từ khoá, ô chọn quận, khoảng giá, nút Lọc / Bỏ lọc.
                           khi_loc là hàm của tab Dữ liệu, gọi mỗi khi điều kiện lọc đổi
    loc(df)             -> Trả về bảng đã lọc theo các ô đang nhập
    dat_lai_o()         -> Đưa các ô lọc về mặc định (KHÔNG tự lọc lại)
    bo_loc()            -> Đưa các ô lọc về mặc định rồi lọc lại
    dang_loc()          -> True nếu đang có ít nhất 1 điều kiện lọc
    cap_nhat_quan(df)   -> Nạp lại danh sách quận theo dữ liệu hiện tại
"""
from PyQt6.QtWidgets import (QComboBox, QDoubleSpinBox, QGroupBox, QHBoxLayout, QLabel,
                             QLineEdit, QPushButton)

from xu_ly import tim_kiem


class KhungTimKiem(QGroupBox):
    def __init__(self, khi_loc):
        super().__init__("Tìm kiếm & lọc")
        self.khi_loc = khi_loc

        self.o_tu_khoa = QLineEdit()
        self.o_tu_khoa.setPlaceholderText("Từ khoá: quận hoặc loại hình...")
        self.o_tu_khoa.returnPressed.connect(self.khi_loc)          # gõ Enter là lọc
        self.o_quan = QComboBox()
        self.o_quan.activated.connect(lambda _: self.khi_loc())     # chọn quận là lọc luôn
        self.o_gia_min = QDoubleSpinBox()
        self.o_gia_max = QDoubleSpinBox()
        for o in (self.o_gia_min, self.o_gia_max):
            o.setRange(0, 1000)
            o.setSuffix(" tỷ")
        self.o_gia_max.setValue(1000)

        nut_loc = QPushButton("Lọc")
        nut_loc.clicked.connect(self.khi_loc)
        nut_bo = QPushButton("Bỏ lọc")
        nut_bo.clicked.connect(self.bo_loc)

        hang = QHBoxLayout(self)
        hang.addWidget(self.o_tu_khoa, 2)
        hang.addWidget(QLabel("Quận"))
        hang.addWidget(self.o_quan, 1)
        hang.addWidget(QLabel("Giá từ"))
        hang.addWidget(self.o_gia_min)
        hang.addWidget(QLabel("đến"))
        hang.addWidget(self.o_gia_max)
        hang.addWidget(nut_loc)
        hang.addWidget(nut_bo)

    def loc(self, df):
        """Lọc theo từ khoá, quận, khoảng giá."""
        return tim_kiem.loc_tong_hop(df, self.o_tu_khoa.text().strip(), self.o_quan.currentText(),
                                     self.o_gia_min.value(), self.o_gia_max.value())

    def dat_lai_o(self):
        """Đưa các ô lọc về mặc định."""
        self.o_tu_khoa.clear()
        self.o_quan.setCurrentText("Tất cả")
        self.o_gia_min.setValue(0)
        self.o_gia_max.setValue(1000)

    def bo_loc(self):
        """Đưa các ô lọc về mặc định rồi lọc lại (tức là hiện tất cả)."""
        self.dat_lai_o()
        self.khi_loc()

    def dang_loc(self):
        """Có điều kiện lọc nào khác mặc định không."""
        return (self.o_tu_khoa.text().strip() != "" or self.o_quan.currentText() != "Tất cả"
                or self.o_gia_min.value() != 0 or self.o_gia_max.value() != 1000)

    def cap_nhat_quan(self, df):
        """Nạp lại danh sách quận, giữ quận đang chọn nếu vẫn còn."""
        dang_chon = self.o_quan.currentText()
        cac_quan = ["Tất cả"] + sorted(df["Quan"].dropna().astype(str).unique())
        self.o_quan.clear()
        self.o_quan.addItems(cac_quan)
        self.o_quan.setCurrentText(dang_chon if dang_chon in cac_quan else "Tất cả")
