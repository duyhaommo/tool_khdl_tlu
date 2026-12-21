"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : giao_dien/tab_dashboard.py
Nhiệm vụ  : Tab 5 "Dashboard Tableau" - XEM các dashboard Tableau Public ngay trong app.

Tab gồm 2 phần, xếp từ trên xuống:
    Hàng nút : bên trái  - ô chọn dashboard + nút Mở, + Thêm link, Sửa, Xoá
               bên phải  - nút "Đăng nhập Tableau ↗" -> mở Tableau Public bằng trình duyệt ngoài
                           (Chrome...) để đăng nhập, tải dữ liệu lên, dựng dashboard. Trong app chỉ để XEM.
    Dưới cùng: trình duyệt (QWebEngineView) hiện dashboard đang chọn

Danh sách dashboard lưu ở du_lieu/danh_sach_dashboard.json.
Đọc / ghi / thêm / sửa / xoá danh sách nằm ở xu_ly/ds_dashboard.py, file này chỉ gọi sang.

Cần cài: pip install PyQt6-WebEngine

Các hàm trong file (thuộc class TabDashboard):
    __init__()           -> Tạo hàng nút và trình duyệt
    nap_o_chon(chon)     -> Nạp tên các dashboard vào ô chọn, chọn sẵn dòng thứ `chon`
    luu_va_nap(chon)     -> Ghi danh sách ra file rồi nạp lại ô chọn (dùng sau Thêm / Sửa / Xoá)
    mo_dashboard()       -> Mở dashboard đang chọn trong trình duyệt
    hoi_ten_va_link(...) -> Hộp thoại hỏi tên và link (dùng chung cho Thêm / Sửa)
    them_dashboard()     -> Thêm dashboard mới
    sua_dashboard()      -> Sửa tên / link dashboard đang chọn
    xoa_dashboard()      -> Xoá dashboard đang chọn (có hỏi lại)
    dang_nhap_tableau()  -> Mở Tableau Public bằng trình duyệt ngoài
    lam_moi()            -> Lần đầu bấm vào tab thì mở dashboard đang chọn
"""
from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QDesktopServices
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWidgets import (QComboBox, QHBoxLayout, QInputDialog, QLabel, QMessageBox,
                             QPushButton, QVBoxLayout, QWidget)

from giao_dien import tien_ich
from xu_ly import ds_dashboard

TRANG_TABLEAU = "https://public.tableau.com/app/discover"


# Người làm: Bảo | Dùng bởi: Hảo (main.py)
class TabDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.danh_sach = ds_dashboard.doc_danh_sach()   # list các {"ten": ..., "link": ...}

        # Hàng nút - bên trái: chọn dashboard + Mở / Thêm / Sửa / Xoá
        self.o_chon = QComboBox()
        self.o_chon.setMinimumWidth(300)
        self.o_chon.activated.connect(self.mo_dashboard)            # chọn là mở luôn
        hang = QHBoxLayout()
        hang.addWidget(QLabel("Dashboard:"))
        hang.addWidget(self.o_chon)
        for chu, ham in (("Mở", self.mo_dashboard), ("+ Thêm link", self.them_dashboard),
                         ("Sửa", self.sua_dashboard), ("Xoá", self.xoa_dashboard)):
            nut = QPushButton(chu)
            nut.clicked.connect(ham)
            hang.addWidget(nut)

        # Hàng nút - bên phải: đăng nhập Tableau bằng trình duyệt ngoài
        hang.addStretch()                        # khoảng trống đẩy nút này sang mép phải
        nut_dang_nhap = QPushButton("Đăng nhập Tableau ↗")
        nut_dang_nhap.setToolTip("Mở Tableau Public bằng trình duyệt ngoài để đăng nhập, dựng dashboard")
        nut_dang_nhap.clicked.connect(self.dang_nhap_tableau)
        hang.addWidget(nut_dang_nhap)

        # Dưới cùng: trình duyệt hiện dashboard
        self.trinh_duyet = QWebEngineView()

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang)
        bo_cuc.addWidget(self.trinh_duyet, 1)    # số 1: trình duyệt chiếm hết phần còn lại
        self.nap_o_chon(0)

    # Người làm: Bảo | Chỉ dùng trong file này
    def nap_o_chon(self, chon):
        """Nạp tên các dashboard vào ô chọn, rồi chọn sẵn dòng thứ `chon`."""
        self.o_chon.clear()
        self.o_chon.addItems([d["ten"] for d in self.danh_sach])
        self.o_chon.setCurrentIndex(chon)

    # Người làm: Bảo | Chỉ dùng trong file này
    def luu_va_nap(self, chon):
        """Ghi danh sách ra file json, rồi nạp lại ô chọn."""
        ds_dashboard.luu_danh_sach(self.danh_sach)
        self.nap_o_chon(chon)

    # Người làm: Bảo | Chỉ dùng trong file này
    def mo_dashboard(self):
        """Mở dashboard đang chọn trong trình duyệt của app."""
        vi_tri = self.o_chon.currentIndex()
        if vi_tri < 0:
            tien_ich.bao_loi(self, "Chưa có dashboard nào. Bấm '+ Thêm link' để thêm.")
            return
        self.trinh_duyet.setUrl(QUrl(self.danh_sach[vi_tri]["link"]))

    # Người làm: Bảo | Chỉ dùng trong file này
    def hoi_ten_va_link(self, tieu_de, ten="", link=""):
        """Hỏi tên rồi hỏi link. Trả về (ten, link), hoặc None nếu bấm Huỷ / bỏ trống."""
        ten, ok = QInputDialog.getText(self, tieu_de, "Tên dashboard:", text=ten)
        if not ok or not ten.strip():
            return None
        link, ok = QInputDialog.getText(self, tieu_de, "Dán link dashboard Tableau:", text=link)
        if not ok or not link.strip():
            return None
        return ten, link

    # Người làm: Bảo | Chỉ dùng trong file này
    def them_dashboard(self):
        """Thêm dashboard mới vào cuối danh sách rồi mở luôn."""
        kq = self.hoi_ten_va_link("Thêm dashboard")
        if kq is None:
            return
        self.danh_sach = ds_dashboard.them(self.danh_sach, *kq)
        self.luu_va_nap(len(self.danh_sach) - 1)
        self.mo_dashboard()

    # Người làm: Bảo | Chỉ dùng trong file này
    def sua_dashboard(self):
        """Sửa tên / link của dashboard đang chọn rồi mở lại."""
        vi_tri = self.o_chon.currentIndex()
        if vi_tri < 0:
            return
        cu = self.danh_sach[vi_tri]
        kq = self.hoi_ten_va_link("Sửa dashboard", cu["ten"], cu["link"])
        if kq is None:
            return
        self.danh_sach = ds_dashboard.sua(self.danh_sach, vi_tri, *kq)
        self.luu_va_nap(vi_tri)
        self.mo_dashboard()

    # Người làm: Bảo | Chỉ dùng trong file này
    def xoa_dashboard(self):
        """Hỏi lại, rồi xoá dashboard đang chọn."""
        vi_tri = self.o_chon.currentIndex()
        if vi_tri < 0:
            return
        ten = self.danh_sach[vi_tri]["ten"]
        tra_loi = QMessageBox.question(self, "Xác nhận", f"Xoá dashboard '{ten}'?")
        if tra_loi != QMessageBox.StandardButton.Yes:
            return
        self.danh_sach = ds_dashboard.xoa(self.danh_sach, vi_tri)
        self.luu_va_nap(0)

    # Người làm: Bảo | Chỉ dùng trong file này
    def dang_nhap_tableau(self):
        """Mở Tableau Public bằng trình duyệt ngoài để đăng nhập, dựng dashboard."""
        QDesktopServices.openUrl(QUrl(TRANG_TABLEAU))

    # Người làm: Bảo | Dùng bởi: Hảo (main.py)
    def lam_moi(self):
        """Lần đầu bấm vào tab (trình duyệt chưa mở trang nào) thì mở dashboard đang chọn."""
        if self.trinh_duyet.url().isEmpty() and self.danh_sach:
            self.mo_dashboard()
