"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : giao_dien/khung_thao_tac.py
Nhiệm vụ  : Khung "Sắp xếp" trong tab Dữ liệu.
            Sắp xếp CÁC CĂN ĐANG LỌC ở khung Tìm kiếm. Logic nằm ở xu_ly/thao_tac.py.

Các hàm trong file (thuộc class KhungThaoTac):
    __init__(khi_thao_tac) -> Tạo ô chọn cột, ô chọn chiều, nút Sắp xếp.
                              khi_thao_tac(ham, mo_ta) là hàm của tab Dữ liệu:
                              nhận 1 hàm biến đổi bảng và câu mô tả để hiện kết quả
    sap_xep()              -> Gửi yêu cầu sắp xếp
    cap_nhat_cot(df)       -> Nạp lại danh sách cột theo dữ liệu hiện tại
"""
from PyQt6.QtWidgets import QComboBox, QGroupBox, QHBoxLayout, QLabel, QPushButton

from xu_ly import thao_tac


# Người làm: Hưng | Dùng bởi: Hảo (tab_du_lieu.py)
class KhungThaoTac(QGroupBox):
    def __init__(self, khi_thao_tac):
        super().__init__("Sắp xếp các căn đang lọc")
        self.khi_thao_tac = khi_thao_tac

        self.o_cot = QComboBox()
        self.o_chieu = QComboBox()
        self.o_chieu.addItems(["Giảm dần", "Tăng dần"])
        nut = QPushButton("Sắp xếp")
        nut.clicked.connect(self.sap_xep)

        hang = QHBoxLayout(self)
        for w in (QLabel("Sắp xếp theo"), self.o_cot, self.o_chieu, nut):
            hang.addWidget(w)
        hang.addStretch()

    # Người làm: Hưng | Chỉ dùng trong file này
    def sap_xep(self):
        """Sắp xếp các căn đang lọc."""
        cot = self.o_cot.currentText()
        tang = self.o_chieu.currentText() == "Tăng dần"
        self.khi_thao_tac(lambda df: thao_tac.sap_xep(df, cot, tang),
                          f"Sắp xếp theo {cot} ({self.o_chieu.currentText().lower()})")

    # Người làm: Hưng | Dùng bởi: Hảo (tab_du_lieu.py)
    def cap_nhat_cot(self, df):
        """Nạp lại danh sách cột; lần đầu chọn sẵn cột Gia."""
        dang_chon = self.o_cot.currentText()
        self.o_cot.clear()
        self.o_cot.addItems(list(df.columns))
        self.o_cot.setCurrentText(dang_chon if dang_chon in df.columns else "Gia")
