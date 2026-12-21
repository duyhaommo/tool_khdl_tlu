"""
Người làm : Người A (Lê Duy Hảo)
File      : main.py
Nhiệm vụ  : Điểm khởi chạy app. Tạo cửa sổ chính, nạp 5 tab từ thư mục giao_dien.
            Người dùng tự mở file dữ liệu ở tab Dữ liệu. File này KHÔNG chứa xử lý dữ liệu.

Cách chạy (đứng trong thư mục Lab_Btlkhdl):
    python main.py

5 tab của app:
    1. Trang chủ             -> giao_dien/tab_trang_chu.py
    2. Dữ liệu               -> giao_dien/tab_du_lieu.py   (nhập/xuất + lọc + thao tác)
    3. Quản lý (CRUD)        -> giao_dien/tab_crud.py
    4. Phân tích & Dự đoán   -> giao_dien/tab_phan_tich.py (thống kê + biểu đồ + dự đoán)
    5. Dashboard Tableau     -> giao_dien/tab_dashboard.py

Các hàm trong file:
    tao_cua_so()   -> Tạo cửa sổ chính với 5 tab + thanh trạng thái, nối chuyển tab -> lam_moi()
    main()         -> Tạo QApplication, mở cửa sổ, chạy vòng lặp sự kiện
"""
import os
import sys

# Import các tab TRƯỚC khi tạo QApplication (tab Dashboard cần điều này)
from giao_dien.tab_trang_chu import TabTrangChu
from giao_dien.tab_du_lieu import TabDuLieu
from giao_dien.tab_crud import TabCrud
from giao_dien.tab_phan_tich import TabPhanTich
from giao_dien.tab_dashboard import TabDashboard
from PyQt6.QtWidgets import QApplication, QMainWindow, QTabWidget

import du_lieu_chung


# Người làm: Hảo | Chỉ dùng trong file này
def tao_cua_so():
    """Tạo cửa sổ chính chứa 5 tab, trả về cửa sổ."""
    cua_so = QMainWindow()
    cua_so.setWindowTitle("Phân tích & Dự đoán Giá nhà Hà Nội - Nhóm 01")
    cua_so.resize(1280, 800)
    cua_so.statusBar()                       # thanh trạng thái để hiện thông báo nhỏ

    tab_trang_chu = TabTrangChu()
    tab_du_lieu = TabDuLieu()

    khung_tab = QTabWidget()
    khung_tab.addTab(tab_trang_chu, "Trang chủ")
    khung_tab.addTab(tab_du_lieu, "Dữ liệu")
    khung_tab.addTab(TabCrud(), "Quản lý (CRUD)")
    khung_tab.addTab(TabPhanTich(), "Phân tích và Dự đoán")  
    khung_tab.addTab(TabDashboard(), "Dashboard Tableau")

    # Mỗi lần chuyển tab -> gọi lam_moi() của tab đó để hiện dữ liệu mới nhất
    khung_tab.currentChanged.connect(lambda chi_so: khung_tab.widget(chi_so).lam_moi())

    cua_so.setCentralWidget(khung_tab)
    return cua_so


# Người làm: Hảo | Chỉ dùng trong file này
def main():
    app = QApplication(sys.argv)
    cua_so = tao_cua_so()
    os.makedirs(du_lieu_chung.THU_MUC_RA, exist_ok=True)
    cua_so.show()
    cua_so.raise_()            # đưa cửa sổ lên trên cùng (Mac hay mở app phía sau VS Code)
    cua_so.activateWindow()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
