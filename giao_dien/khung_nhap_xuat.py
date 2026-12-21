"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : giao_dien/khung_nhap_xuat.py
Nhiệm vụ  : Khung "Tệp dữ liệu" nằm trên cùng tab Dữ liệu.
            Mở file -> TỰ ĐỘNG làm sạch + phân loại -> hiện thông báo nhỏ ở đáy cửa sổ.

Các hàm trong file (thuộc class KhungNhapXuat):
    __init__(khi_thay_doi, lay_bang_dang_xem)
                           -> Tạo nút Mở file, ô "Xem bảng gốc", nhãn thông tin, nút Xuất.
                              khi_thay_doi là hàm của tab Dữ liệu, gọi khi dữ liệu đổi;
                              lay_bang_dang_xem là hàm trả về bảng đang hiện trên màn hình
    chon_file()            -> Hộp thoại chọn file .csv / .xlsx
    nap_file(duong_dan)    -> Đọc file, tự làm sạch, lưu vào du_lieu_chung, báo kết quả
    xuat_bang_dang_xem()   -> Ghi bảng đang hiện (đã lọc / sắp xếp / nhóm) ra .csv / .xlsx
"""
import os

from PyQt6.QtWidgets import QFileDialog, QGroupBox, QHBoxLayout, QLabel, QPushButton

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import dau_vao, lam_sach, phan_loai


# Người làm: Hưng | Dùng bởi: Hảo (tab_du_lieu.py)
class KhungNhapXuat(QGroupBox):
    def __init__(self, khi_thay_doi, lay_bang_dang_xem):
        super().__init__("Tệp dữ liệu")
        self.khi_thay_doi = khi_thay_doi
        self.lay_bang_dang_xem = lay_bang_dang_xem

        nut_mo = QPushButton("Mở file CSV / Excel")
        nut_mo.clicked.connect(self.chon_file)
        self.nhan = QLabel("Chưa có dữ liệu")
        nut_xuat = QPushButton("Xuất bảng đang xem (CSV / Excel)")
        nut_xuat.clicked.connect(self.xuat_bang_dang_xem)

        hang = QHBoxLayout(self)
        hang.addWidget(nut_mo)
        hang.addWidget(self.nhan, 1)
        hang.addWidget(nut_xuat)

    # Người làm: Hưng | Chỉ dùng trong file này
    def chon_file(self):
        """Mở hộp thoại chọn file rồi nạp vào app."""
        duong_dan, _ = QFileDialog.getOpenFileName(
            self, "Chọn file dữ liệu", "", "Dữ liệu (*.csv *.xlsx)")
        if duong_dan:
            self.nap_file(duong_dan)

    # Người làm: Hưng | Chỉ dùng trong file này
    def nap_file(self, duong_dan):
        """Đọc file, tự động làm sạch + phân loại, báo số dòng bị loại."""
        try:
            goc = dau_vao.doc_file(duong_dan)
        except Exception as loi:
            tien_ich.bao_loi(self, f"Không đọc được file:\n{loi}")
            return

        sach, bao_cao = lam_sach.lam_sach_co_bao_cao(goc)
        sach = phan_loai.phan_loai(sach)

        du_lieu_chung.df = sach
        du_lieu_chung.da_lam_sach = True

        self.nhan.setText(f"{os.path.basename(duong_dan)}:  {len(goc)} dòng gốc  ->  "
                          f"{len(sach)} dòng sạch")
        chi_tiet = ", ".join(f"{so} dòng {ly_do}" for ly_do, so in bao_cao.items() if so > 0)
        tien_ich.thong_bao_nho(self, f"Đã tự động làm sạch: loại {chi_tiet or '0 dòng'} "
                                     f"-> còn {len(sach)} dòng.")
        self.khi_thay_doi()

    # Người làm: Hưng | Chỉ dùng trong file này
    def xuat_bang_dang_xem(self):
        """Ghi đúng bảng đang hiện (đã lọc / sắp xếp / nhóm) ra file."""
        bang = self.lay_bang_dang_xem()
        if bang is None or len(bang) == 0:
            tien_ich.bao_loi(self, "Chưa có bảng để xuất.")
            return
        duong_dan, _ = QFileDialog.getSaveFileName(
            self, "Lưu file", os.path.join(du_lieu_chung.THU_MUC_RA, "gia_nha_ket_qua.csv"),
            "CSV (*.csv);;Excel (*.xlsx)")
        if duong_dan:
            dau_vao.ghi_file(bang, duong_dan)
            tien_ich.thong_bao_nho(self, f"Đã lưu: {duong_dan}")
