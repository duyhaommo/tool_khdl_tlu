"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_dashboard.py
Nhiệm vụ  : Tab 5 "Dashboard Tableau" - một TRÌNH DUYỆT CHROMIUM nằm ngay trong app.
            QWebEngineView dùng chính lõi Chromium (lõi của Chrome), nên Tableau Public
            chạy trong tab này giống như khi mở bằng Chrome.

Làm được gì trong tab này:
    - Lưu NHIỀU link dashboard, chọn trong danh sách để xem; thêm / sửa / xoá ngay trong app
      (lưu ở du_lieu/danh_sach_dashboard.json, logic ở xu_ly/ds_dashboard.py)
    - Link dán vào được tự sửa cho chuẩn (link trang sửa /authoring/ -> link trang xem /views/)
    - Vào Tableau Public, đăng nhập (đăng nhập được GIỮ LẠI cho lần mở app sau)
    - Bấm "Xuất dữ liệu cho Tableau" rồi tải file csv lên Tableau ngay trong app
    - File tải về từ Tableau (ảnh, PDF...) được lưu vào thư mục ket_qua

Cần cài: pip install PyQt6-WebEngine
Nếu thiếu gói này, tab tự chuyển sang mở link bằng trình duyệt ngoài.

Các thành phần trong file:
    class TrangWeb             -> Trang web cho phép link "mở cửa sổ mới" mở ngay trong tab này
        createWindow()         -> Trả về chính trang hiện tại thay vì mở cửa sổ mới
    class TabDashboard         -> Giao diện tab
        __init__()             -> Tạo thanh điều hướng, hàng quản lý dashboard, các nút nhanh
        nap_o_chon(chon)       -> Nạp danh sách dashboard vào ô chọn
        mo_dashboard_dang_chon() -> Mở dashboard đang chọn trong ô chọn
        hoi_ten_va_link(...)   -> Hộp thoại hỏi tên và link (dùng chung cho Thêm / Sửa)
        them_dashboard()       -> Thêm dashboard mới (dán link)
        luu_trang_dang_xem()   -> Lưu trang đang mở thành 1 dashboard trong danh sách
        sua_dashboard()        -> Sửa tên / link dashboard đang chọn
        xoa_dashboard()        -> Xoá dashboard đang chọn (có hỏi lại)
        bat_trinh_duyet()      -> Tạo trình duyệt ở lần đầu bấm vào tab (không tạo lúc mở app)
        tao_trinh_duyet()      -> Tạo trình duyệt có hồ sơ riêng (giữ cookie đăng nhập)
        di_toi(link)           -> Mở 1 link trong trình duyệt
        di_toi_o_dia_chi()     -> Mở link đang gõ trong thanh địa chỉ
        xuat_du_lieu()         -> Ghi file csv cho Tableau vào ket_qua
        mo_chrome_ngoai()      -> Mở trang đang xem bằng trình duyệt ngoài
        khi_tai_xong(...)      -> Báo trạng thái tải trang
        khi_tai_file(req)      -> Lưu file tải về vào thư mục ket_qua
        lam_moi()              -> Lần đầu vào tab thì gọi bat_trinh_duyet()
"""
import os

from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QDesktopServices
from PyQt6.QtWidgets import (QComboBox, QHBoxLayout, QInputDialog, QLabel, QLineEdit,
                             QMessageBox, QPushButton, QVBoxLayout, QWidget)

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import ds_dashboard, xuat_tableau

# QtWebEngine phải được import TRƯỚC khi tạo QApplication -> đặt ở đầu file
try:
    from PyQt6.QtWebEngineCore import QWebEnginePage, QWebEngineProfile
    from PyQt6.QtWebEngineWidgets import QWebEngineView
    CO_WEB_ENGINE = True
except ImportError:
    CO_WEB_ENGINE = False
    QWebEnginePage = object        # để dòng "class TrangWeb(...)" bên dưới không lỗi

TRANG_TABLEAU = "https://public.tableau.com/app/discover"


class TrangWeb(QWebEnginePage):
    """Tableau hay mở cửa sổ mới khi đăng nhập / xem viz: cho mở luôn trong tab này."""

    def createWindow(self, _kieu):
        return self


class TabDashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.danh_sach = ds_dashboard.doc_danh_sach()

        # Hàng 1: thanh điều hướng giống trình duyệt
        self.nut_lui = QPushButton("◀")
        self.nut_toi = QPushButton("▶")
        self.nut_tai_lai = QPushButton("⟳")
        for nut in (self.nut_lui, self.nut_toi, self.nut_tai_lai):
            nut.setFixedWidth(36)
        self.o_dia_chi = QLineEdit()
        self.o_dia_chi.setPlaceholderText("Nhập địa chỉ web rồi nhấn Enter...")
        self.o_dia_chi.returnPressed.connect(self.di_toi_o_dia_chi)
        hang_1 = QHBoxLayout()
        for w in (self.nut_lui, self.nut_toi, self.nut_tai_lai):
            hang_1.addWidget(w)
        hang_1.addWidget(self.o_dia_chi, 1)

        # Hàng 2: quản lý danh sách dashboard
        self.o_chon = QComboBox()
        self.o_chon.setMinimumWidth(260)
        self.o_chon.activated.connect(lambda _: self.mo_dashboard_dang_chon())  # chọn là mở luôn
        nut_mo = QPushButton("Mở")
        nut_them = QPushButton("+ Thêm link")
        nut_luu = QPushButton("Lưu trang đang xem")
        nut_sua = QPushButton("Sửa")
        nut_xoa = QPushButton("Xoá")
        nut_mo.clicked.connect(self.mo_dashboard_dang_chon)
        nut_them.clicked.connect(self.them_dashboard)
        nut_luu.clicked.connect(self.luu_trang_dang_xem)
        nut_sua.clicked.connect(self.sua_dashboard)
        nut_xoa.clicked.connect(self.xoa_dashboard)
        hang_2 = QHBoxLayout()
        hang_2.addWidget(QLabel("Dashboard:"))
        hang_2.addWidget(self.o_chon, 1)
        for nut in (nut_mo, nut_them, nut_luu, nut_sua, nut_xoa):
            hang_2.addWidget(nut)

        # Hàng 3: các nút nhanh
        nut_tableau = QPushButton("Trang Tableau Public")
        nut_xuat = QPushButton("Xuất dữ liệu cho Tableau")
        nut_ngoai = QPushButton("Mở bằng Chrome ngoài")
        nut_tableau.clicked.connect(lambda: self.di_toi(TRANG_TABLEAU))
        nut_xuat.clicked.connect(self.xuat_du_lieu)
        nut_ngoai.clicked.connect(self.mo_chrome_ngoai)
        self.nhan_trang_thai = QLabel("")
        hang_3 = QHBoxLayout()
        for nut in (nut_tableau, nut_xuat, nut_ngoai):
            hang_3.addWidget(nut)
        hang_3.addWidget(self.nhan_trang_thai, 1)

        self.bo_cuc = QVBoxLayout(self)
        self.bo_cuc.addLayout(hang_1)
        self.bo_cuc.addLayout(hang_2)
        self.bo_cuc.addLayout(hang_3)
        self.nap_o_chon()

        # Trình duyệt KHÔNG tạo ngay khi mở app, chỉ tạo khi bấm vào tab này lần đầu:
        # app khởi động nhanh hơn, và nếu trình duyệt có lỗi thì không kéo sập các tab khác
        self.trinh_duyet = None
        if CO_WEB_ENGINE:
            self.nhan_cho = QLabel("Trình duyệt sẽ khởi động khi bạn mở tab này.")
        else:
            for nut in (self.nut_lui, self.nut_toi, self.nut_tai_lai):
                nut.setEnabled(False)
            self.nhan_cho = QLabel("Chưa cài PyQt6-WebEngine (pip install PyQt6-WebEngine).\n"
                                   "Tạm thời các link sẽ mở bằng trình duyệt ngoài.")
        self.bo_cuc.addWidget(self.nhan_cho)
        self.bo_cuc.addStretch()

    # Quản lý danh sách dashboard

    def nap_o_chon(self, chon=None):
        """Nạp tên các dashboard vào ô chọn; chon = vị trí muốn chọn sẵn."""
        self.o_chon.clear()
        self.o_chon.addItems([d["ten"] for d in self.danh_sach])
        if not self.danh_sach:
            self.o_chon.setPlaceholderText("Chưa có dashboard - bấm '+ Thêm link'")
        elif chon is not None:
            self.o_chon.setCurrentIndex(chon)

    def mo_dashboard_dang_chon(self):
        """Mở dashboard đang chọn."""
        vi_tri = self.o_chon.currentIndex()
        if vi_tri < 0:
            tien_ich.bao_loi(self, "Chưa có dashboard nào. Bấm '+ Thêm link' để thêm.")
            return
        self.di_toi(self.danh_sach[vi_tri]["link"])

    def hoi_ten_va_link(self, tieu_de, ten="", link=""):
        """Hỏi tên rồi hỏi link; trả về (ten, link) hoặc None nếu người dùng bấm Huỷ / bỏ trống."""
        ten, ok = QInputDialog.getText(self, tieu_de, "Tên hiển thị của dashboard:", text=ten)
        if not ok or not ten.strip():
            return None
        link, ok = QInputDialog.getText(self, tieu_de, "Dán link dashboard Tableau:", text=link)
        if not ok or not link.strip():
            return None
        return ten, link

    def them_dashboard(self):
        """Thêm dashboard mới, lưu file, mở luôn dashboard vừa thêm."""
        kq = self.hoi_ten_va_link("Thêm dashboard")
        if kq is None:
            return
        self.danh_sach = ds_dashboard.them(self.danh_sach, *kq)
        ds_dashboard.luu_danh_sach(self.danh_sach)
        self.nap_o_chon(chon=len(self.danh_sach) - 1)
        self.mo_dashboard_dang_chon()
        tien_ich.thong_bao_nho(self, f"Đã thêm dashboard '{kq[0].strip()}'.")

    def luu_trang_dang_xem(self):
        """Lưu trang đang mở trong trình duyệt thành 1 dashboard (chỉ cần đặt tên)."""
        link = self.o_dia_chi.text().strip()
        if not link:
            tien_ich.bao_loi(self, "Chưa mở trang nào.")
            return
        ten, ok = QInputDialog.getText(self, "Lưu trang đang xem", "Tên hiển thị của dashboard:")
        if not ok or not ten.strip():
            return
        self.danh_sach = ds_dashboard.them(self.danh_sach, ten, link)
        ds_dashboard.luu_danh_sach(self.danh_sach)
        self.nap_o_chon(chon=len(self.danh_sach) - 1)
        tien_ich.thong_bao_nho(self, f"Đã lưu '{ten.strip()}' vào danh sách dashboard.")

    def sua_dashboard(self):
        """Sửa tên / link của dashboard đang chọn."""
        vi_tri = self.o_chon.currentIndex()
        if vi_tri < 0:
            return
        cu = self.danh_sach[vi_tri]
        kq = self.hoi_ten_va_link("Sửa dashboard", cu["ten"], cu["link"])
        if kq is None:
            return
        self.danh_sach = ds_dashboard.sua(self.danh_sach, vi_tri, *kq)
        ds_dashboard.luu_danh_sach(self.danh_sach)
        self.nap_o_chon(chon=vi_tri)
        self.mo_dashboard_dang_chon()

    def xoa_dashboard(self):
        """Xoá dashboard đang chọn sau khi hỏi lại."""
        vi_tri = self.o_chon.currentIndex()
        if vi_tri < 0:
            return
        ten = self.danh_sach[vi_tri]["ten"]
        dong_y = QMessageBox.question(self, "Xác nhận", f"Xoá dashboard '{ten}' khỏi danh sách?")
        if dong_y != QMessageBox.StandardButton.Yes:
            return
        self.danh_sach = ds_dashboard.xoa(self.danh_sach, vi_tri)
        ds_dashboard.luu_danh_sach(self.danh_sach)
        self.nap_o_chon(chon=0 if self.danh_sach else None)
        tien_ich.thong_bao_nho(self, f"Đã xoá '{ten}'.")

    # Trình duyệt

    def bat_trinh_duyet(self):
        """Tạo trình duyệt ở lần đầu cần dùng, rồi mở dashboard đầu danh sách (hoặc Tableau Public)."""
        if self.trinh_duyet is not None or not CO_WEB_ENGINE:
            return
        self.tao_trinh_duyet()
        self.nhan_cho.hide()
        self.bo_cuc.insertWidget(3, self.trinh_duyet, 1)
        dau_tien = self.danh_sach[0]["link"] if self.danh_sach else TRANG_TABLEAU
        self.trinh_duyet.setUrl(QUrl(dau_tien))

    def tao_trinh_duyet(self):
        """Tạo trình duyệt với hồ sơ riêng tên 'lab_btlkhdl' để lần sau mở app vẫn còn đăng nhập."""
        self.ho_so = QWebEngineProfile("lab_btlkhdl", self)
        self.ho_so.setPersistentCookiesPolicy(
            QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies)
        self.ho_so.downloadRequested.connect(self.khi_tai_file)

        self.trinh_duyet = QWebEngineView()
        self.trinh_duyet.setPage(TrangWeb(self.ho_so, self.trinh_duyet))

        self.nut_lui.clicked.connect(self.trinh_duyet.back)
        self.nut_toi.clicked.connect(self.trinh_duyet.forward)
        self.nut_tai_lai.clicked.connect(self.trinh_duyet.reload)
        self.trinh_duyet.urlChanged.connect(lambda url: self.o_dia_chi.setText(url.toString()))
        self.trinh_duyet.loadProgress.connect(
            lambda pt: self.nhan_trang_thai.setText(f"Đang tải... {pt}%"))
        self.trinh_duyet.loadFinished.connect(self.khi_tai_xong)

    def di_toi(self, link):
        """Mở link trong trình duyệt của app (hoặc trình duyệt ngoài nếu thiếu WebEngine)."""
        if not link.startswith("http"):
            link = "https://" + link
        self.bat_trinh_duyet()
        if self.trinh_duyet is not None:
            self.trinh_duyet.setUrl(QUrl(link))
        else:
            QDesktopServices.openUrl(QUrl(link))

    def di_toi_o_dia_chi(self):
        """Mở địa chỉ đang gõ trong thanh địa chỉ."""
        link = self.o_dia_chi.text().strip()
        if link:
            self.di_toi(link)

    def xuat_du_lieu(self):
        """Ghi file csv cho Tableau, để tải lên Tableau Public ngay trong tab này."""
        if not tien_ich.can_du_lieu(self, can_lam_sach=True):
            return
        duong_dan = os.path.join(du_lieu_chung.THU_MUC_RA, "gia_nha_tableau.csv")
        xuat_tableau.xuat_cho_tableau(du_lieu_chung.df, duong_dan)
        tien_ich.thong_bao(self, f"Đã xuất: {duong_dan}\n\n"
                                 "Trên Tableau Public, chọn tải dữ liệu lên rồi chọn file này.")

    def mo_chrome_ngoai(self):
        """Mở trang đang xem bằng trình duyệt mặc định của máy."""
        link = self.o_dia_chi.text().strip() or TRANG_TABLEAU
        QDesktopServices.openUrl(QUrl(link))

    def khi_tai_xong(self, thanh_cong):
        """Báo trạng thái sau khi trang tải xong."""
        self.nhan_trang_thai.setText("" if thanh_cong else "Không tải được trang (kiểm tra mạng).")

    def khi_tai_file(self, yeu_cau):
        """Lưu file tải về từ trang web vào thư mục ket_qua."""
        yeu_cau.setDownloadDirectory(du_lieu_chung.THU_MUC_RA)
        yeu_cau.accept()
        self.nhan_trang_thai.setText(f"Đã tải về ket_qua/{yeu_cau.downloadFileName()}")

    def lam_moi(self):
        """Bấm vào tab lần đầu thì khởi động trình duyệt; các lần sau giữ nguyên trang đang xem."""
        self.bat_trinh_duyet()
