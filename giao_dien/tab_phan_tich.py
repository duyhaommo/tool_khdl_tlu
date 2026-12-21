"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_phan_tich.py
Nhiệm vụ  : Tab 4 "Phân tích & Dự đoán" - gom 3 phần vào một tab, chia bằng 3 tab con:
                Thống kê     -> giao_dien/tab_thong_ke.py
                Biểu đồ      -> giao_dien/tab_bieu_do.py
                Dự đoán giá  -> giao_dien/tab_du_doan.py
            Mỗi phần vẫn nằm ở file riêng cho dễ đọc; file này chỉ ghép lại.

Các hàm trong file (thuộc class TabPhanTich):
    __init__()   -> Tạo khung tab con, thêm 3 phần, nối sự kiện chuyển tab con -> lam_moi()
    lam_moi()    -> Làm mới tab con đang mở
"""
from PyQt6.QtWidgets import QTabWidget, QVBoxLayout, QWidget

from giao_dien.tab_bieu_do import TabBieuDo
from giao_dien.tab_du_doan import TabDuDoan
from giao_dien.tab_thong_ke import TabThongKe


# Người làm: Hảo | Dùng bởi: Hảo (main.py)
class TabPhanTich(QWidget):
    def __init__(self):
        super().__init__()
        self.tab_con = QTabWidget()
        self.tab_con.addTab(TabThongKe(), "Thống kê")
        self.tab_con.addTab(TabBieuDo(), "Biểu đồ")
        self.tab_con.addTab(TabDuDoan(), "Dự đoán giá")
        self.tab_con.currentChanged.connect(lambda _: self.lam_moi())

        bo_cuc = QVBoxLayout(self)
        bo_cuc.setContentsMargins(0, 0, 0, 0)
        bo_cuc.addWidget(self.tab_con)

    # Người làm: Hảo | Dùng bởi: Hảo (main.py)
    def lam_moi(self):
        """Chỉ làm mới tab con đang mở (đỡ tính lại cả 3 phần)."""
        self.tab_con.currentWidget().lam_moi()
