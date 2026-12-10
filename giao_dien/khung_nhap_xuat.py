"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/khung_nhap_xuat.py
Nhiệm vụ  : Khung "Tệp dữ liệu" nằm trên cùng tab Dữ liệu.
            Mở file -> TỰ ĐỘNG làm sạch + phân loại -> hiện thông báo nhỏ ở đáy cửa sổ.

Các hàm trong file (thuộc class KhungNhapXuat):
    __init__(khi_thay_doi) -> Tạo nút Mở file, ô "Xem bảng gốc", nhãn thông tin.
                              khi_thay_doi là hàm của tab Dữ liệu, gọi khi dữ liệu đổi
    chon_file()            -> Hộp thoại chọn file .csv / .xlsx
    nap_file(duong_dan)    -> Đọc file, tự làm sạch, lưu vào du_lieu_chung, báo kết quả
    xem_bang_goc()         -> True nếu người dùng đang tick "Xem bảng gốc"
"""
import os

from PyQt6.QtWidgets import QCheckBox, QFileDialog, QGroupBox, QHBoxLayout, QLabel, QPushButton

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import dau_vao, lam_sach, phan_loai


class KhungNhapXuat(QGroupBox):
    def __init__(self, khi_thay_doi):
        super().__init__("Tệp dữ liệu")
        self.khi_thay_doi = khi_thay_doi

        nut_mo = QPushButton("Mở file CSV / Excel")
        nut_mo.clicked.connect(self.chon_file)
        self.o_xem_goc = QCheckBox("Xem bảng gốc (chưa làm sạch)")
        self.o_xem_goc.toggled.connect(lambda _: self.khi_thay_doi())
        self.nhan = QLabel("Chưa có dữ liệu")

        hang = QHBoxLayout(self)
        hang.addWidget(nut_mo)
        hang.addWidget(self.nhan, 1)
        hang.addWidget(self.o_xem_goc)

    def chon_file(self):
        """Mở hộp thoại chọn file rồi nạp vào app."""
        duong_dan, _ = QFileDialog.getOpenFileName(
            self, "Chọn file dữ liệu", "", "Dữ liệu (*.csv *.xlsx)")
        if duong_dan:
            self.nap_file(duong_dan)

    def nap_file(self, duong_dan):
        """Đọc file, tự động làm sạch + phân loại, báo số dòng bị loại."""
        try:
            goc = dau_vao.doc_file(duong_dan)
        except Exception as loi:
            tien_ich.bao_loi(self, f"Không đọc được file:\n{loi}")
            return

        sach, bao_cao = lam_sach.lam_sach_co_bao_cao(goc)
        sach = phan_loai.phan_loai(sach)

        du_lieu_chung.df_goc = goc
        du_lieu_chung.df = sach
        du_lieu_chung.da_lam_sach = True
        du_lieu_chung.mo_hinh = None

        self.nhan.setText(f"{os.path.basename(duong_dan)}:  {len(goc)} dòng gốc  ->  "
                          f"{len(sach)} dòng sạch")
        chi_tiet = ", ".join(f"{so} dòng {ly_do}" for ly_do, so in bao_cao.items() if so > 0)
        tien_ich.thong_bao_nho(self, f"Đã tự động làm sạch: loại {chi_tiet or '0 dòng'} "
                                     f"-> còn {len(sach)} dòng.")
        self.khi_thay_doi()

    def xem_bang_goc(self):
        """Người dùng có đang chọn xem bảng gốc không."""
        return self.o_xem_goc.isChecked()
