"""
Người làm : Người A (Lê Duy Hảo)
File      : main.py
Nhiệm vụ  : Điểm khởi chạy app. Tạo cửa sổ chính, nạp 5 tab từ thư mục giao_dien,
            mở sẵn file dữ liệu mẫu. File này KHÔNG chứa xử lý dữ liệu.

Cách chạy (đứng trong thư mục Lab_Btlkhdl):
    python main.py

5 tab của app:
    1. Trang chủ             -> giao_dien/tab_trang_chu.py
    2. Dữ liệu               -> giao_dien/tab_du_lieu.py   (nhập/xuất + lọc + thao tác)
    3. Quản lý (CRUD)        -> giao_dien/tab_crud.py
    4. Phân tích & Dự đoán   -> giao_dien/tab_phan_tich.py (thống kê + biểu đồ + dự đoán)
    5. Dashboard Tableau     -> giao_dien/tab_dashboard.py

Các hàm trong file:
    bat_loi_chung()-> Bắt mọi lỗi Python trong app, hiện hộp thoại thay vì tắt app
    tao_cua_so()   -> Tạo cửa sổ chính với 5 tab + thanh trạng thái, nối chuyển tab -> lam_moi()
    main()         -> Tạo QApplication, mở cửa sổ, nạp dữ liệu mẫu, chạy vòng lặp sự kiện
"""
import faulthandler
import os
import sys
import traceback

# Nếu app bị sập đột ngột (crash), in ra Terminal dòng code Python đang chạy lúc sập
faulthandler.enable()

# Import các tab TRƯỚC khi tạo QApplication (tab Dashboard cần điều này)
from giao_dien.tab_trang_chu import TabTrangChu
from giao_dien.tab_du_lieu import TabDuLieu
from giao_dien.tab_crud import TabCrud
from giao_dien.tab_phan_tich import TabPhanTich
from giao_dien.tab_dashboard import TabDashboard
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTabWidget

import du_lieu_chung


def bat_loi_chung(kieu_loi, loi, vet):
    """Lỗi Python xảy ra khi bấm nút / chuyển tab: in ra Terminal và hiện hộp thoại,
    thay vì để PyQt6 tắt luôn cả app (mặc định của PyQt6 khi có lỗi chưa bắt)."""
    traceback.print_exception(kieu_loi, loi, vet)
    QMessageBox.critical(None, "Có lỗi xảy ra",
                         f"{kieu_loi.__name__}: {loi}\n\nApp vẫn chạy tiếp. "
                         "Chi tiết lỗi đã in ra Terminal.")


def tao_cua_so():
    """Tạo cửa sổ chính chứa 5 tab, trả về (cửa sổ, tab Trang chủ, tab Dữ liệu)."""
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
    khung_tab.addTab(TabPhanTich(), "Phân tích && Dự đoán")     # "&&" mới hiện ra 1 dấu "&"
    khung_tab.addTab(TabDashboard(), "Dashboard Tableau")

    # Mỗi lần chuyển tab -> gọi lam_moi() của tab đó để hiện dữ liệu mới nhất
    khung_tab.currentChanged.connect(lambda chi_so: khung_tab.widget(chi_so).lam_moi())

    cua_so.setCentralWidget(khung_tab)
    return cua_so, tab_trang_chu, tab_du_lieu


def main():
    app = QApplication(sys.argv)
    sys.excepthook = bat_loi_chung
    cua_so, tab_trang_chu, tab_du_lieu = tao_cua_so()
    os.makedirs(du_lieu_chung.THU_MUC_RA, exist_ok=True)
    cua_so.show()
    cua_so.raise_()            # đưa cửa sổ lên trên cùng (Mac hay mở app phía sau VS Code)
    cua_so.activateWindow()

    # Mở sẵn file mẫu (tự làm sạch)
    if os.path.exists(du_lieu_chung.FILE_MAU):
        tab_du_lieu.khung_nhap_xuat.nap_file(du_lieu_chung.FILE_MAU)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
