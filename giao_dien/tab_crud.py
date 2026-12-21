"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : giao_dien/tab_crud.py
Nhiệm vụ  : Tab 3 "Quản lý (CRUD)" - giao diện CRUD (Thêm, Xem, Sửa, Xoá).
            Logic thêm/sửa/xoá nằm ở xu_ly/crud.py.

Các hàm trong file (thuộc class TabCrud):
    __init__()          -> Tạo bảng bên trái, form nhập + 4 nút bên phải
    lay_du_lieu_form()  -> Đọc các ô nhập thành 1 dict
    dien_form()         -> Bấm vào 1 dòng trong bảng thì đưa dữ liệu dòng đó lên form
    them()              -> Thêm dòng mới từ form
    sua()               -> Sửa dòng đang chọn bằng dữ liệu trên form
    xoa()               -> Xoá dòng đang chọn (có hỏi xác nhận)
    xoa_trang_form()    -> Đưa form về trạng thái trống
    cap_nhat(df, tb)    -> Lưu bảng mới vào du_lieu_chung, tính lại cột phụ, vẽ lại bảng
    lam_moi()           -> Vẽ lại bảng và danh sách Quận / Loại hình trong ô chọn
"""
import pandas as pd
from PyQt6.QtWidgets import (QComboBox, QDoubleSpinBox, QFormLayout, QGroupBox, QHBoxLayout,
                             QMessageBox, QPushButton, QSpinBox, QVBoxLayout, QWidget)

import du_lieu_chung
from giao_dien import tien_ich
from xu_ly import crud


# Người làm: Hưng | Dùng bởi: Hảo (main.py)
class TabCrud(QWidget):
    def __init__(self):
        super().__init__()
        self.bang = tien_ich.tao_bang()
        self.bang.cellClicked.connect(self.dien_form)

        # Ô nhập cho từng cột
        self.o_quan = QComboBox()
        self.o_quan.setEditable(True)            # cho phép gõ quận mới
        self.o_loai = QComboBox()
        self.o_loai.setEditable(True)
        self.o_dien_tich = QDoubleSpinBox()
        self.o_dien_tich.setRange(0, 10000)
        self.o_dien_tich.setSuffix(" m²")
        self.o_phong = QSpinBox()
        self.o_phong.setRange(0, 50)
        self.o_tang = QSpinBox()
        self.o_tang.setRange(0, 100)
        self.o_gia = QDoubleSpinBox()
        self.o_gia.setRange(0, 1000)
        self.o_gia.setDecimals(2)
        self.o_gia.setSuffix(" tỷ")
        self.o_tuoi = QSpinBox()
        self.o_tuoi.setRange(0, 200)
        self.o_tuoi.setSuffix(" năm")
        self.o_tien_ich = QSpinBox()
        self.o_tien_ich.setRange(0, 5)
        self.o_tien_ich.setToolTip("Số tiện ích quanh nhà: trường, chợ, bệnh viện, công viên, xe buýt")

        form = QFormLayout()
        form.addRow("Quận", self.o_quan)
        form.addRow("Loại hình", self.o_loai)
        form.addRow("Diện tích", self.o_dien_tich)
        form.addRow("Số phòng ngủ", self.o_phong)
        form.addRow("Số tầng", self.o_tang)
        form.addRow("Giá", self.o_gia)
        form.addRow("Tuổi nhà", self.o_tuoi)
        form.addRow("Số tiện ích", self.o_tien_ich)

        nut_them = QPushButton("Thêm")
        nut_sua = QPushButton("Sửa dòng đang chọn")
        nut_xoa = QPushButton("Xoá dòng đang chọn")
        nut_trang = QPushButton("Xoá trắng form")
        nut_them.clicked.connect(self.them)
        nut_sua.clicked.connect(self.sua)
        nut_xoa.clicked.connect(self.xoa)
        nut_trang.clicked.connect(self.xoa_trang_form)
        for nut in (nut_them, nut_sua, nut_xoa, nut_trang):
            form.addRow(nut)

        khung_form = QGroupBox("Thông tin căn nhà")
        khung_form.setLayout(form)
        khung_form.setFixedWidth(300)

        bo_cuc = QHBoxLayout(self)
        bo_cuc.addWidget(self.bang)
        bo_cuc.addWidget(khung_form)

    # Người làm: Hưng | Chỉ dùng trong file này
    def lay_du_lieu_form(self):
        """Đọc các ô nhập thành dict có đủ 8 cột gốc."""
        return {
            "Quan": self.o_quan.currentText().strip(),
            "LoaiHinh": self.o_loai.currentText().strip(),
            "DienTich": self.o_dien_tich.value(),
            "SoPhongNgu": self.o_phong.value(),
            "SoTang": self.o_tang.value(),
            "Gia": self.o_gia.value(),
            "TuoiNha": self.o_tuoi.value(),
            "SoTienIch": self.o_tien_ich.value(),
        }

    # Người làm: Hưng | Chỉ dùng trong file này
    def dien_form(self, hang, _cot):
        """Đưa dữ liệu của dòng vừa bấm lên form (ô trống / chữ như "Thỏa thuận" -> 0)."""
        dong = du_lieu_chung.df.iloc[hang]

        def so(gia_tri):
            gia_tri = pd.to_numeric(gia_tri, errors="coerce")
            return 0 if pd.isna(gia_tri) else gia_tri

        self.o_quan.setCurrentText(str(dong["Quan"]))
        self.o_loai.setCurrentText(str(dong["LoaiHinh"]))
        self.o_dien_tich.setValue(float(so(dong["DienTich"])))
        self.o_phong.setValue(int(so(dong["SoPhongNgu"])))
        self.o_tang.setValue(int(so(dong["SoTang"])))
        self.o_gia.setValue(float(so(dong["Gia"])))
        self.o_tuoi.setValue(int(so(dong["TuoiNha"])))
        self.o_tien_ich.setValue(int(so(dong["SoTienIch"])))

    # Người làm: Hưng | Chỉ dùng trong file này
    def them(self):
        """Thêm dòng mới từ form."""
        if not tien_ich.can_du_lieu(self):
            return
        dong = self.lay_du_lieu_form()
        loi = crud.kiem_tra_dong(dong)
        if loi:
            tien_ich.bao_loi(self, loi)
            return
        self.cap_nhat(crud.them_dong(du_lieu_chung.df, dong), "Đã thêm 1 dòng.")
        self.bang.scrollToBottom()

    # Người làm: Hưng | Chỉ dùng trong file này
    def sua(self):
        """Sửa dòng đang chọn."""
        hang = self.bang.currentRow()
        if hang < 0:
            tien_ich.bao_loi(self, "Hãy bấm chọn 1 dòng trong bảng trước.")
            return
        dong = self.lay_du_lieu_form()
        loi = crud.kiem_tra_dong(dong)
        if loi:
            tien_ich.bao_loi(self, loi)
            return
        self.cap_nhat(crud.sua_dong(du_lieu_chung.df, hang, dong), f"Đã sửa dòng {hang}.")

    # Người làm: Hưng | Chỉ dùng trong file này
    def xoa(self):
        """Xoá dòng đang chọn sau khi hỏi xác nhận."""
        hang = self.bang.currentRow()
        if hang < 0:
            tien_ich.bao_loi(self, "Hãy bấm chọn 1 dòng trong bảng trước.")
            return
        dong_y = QMessageBox.question(self, "Xác nhận", f"Xoá dòng {hang}?")
        if dong_y == QMessageBox.StandardButton.Yes:
            self.cap_nhat(crud.xoa_dong(du_lieu_chung.df, hang), f"Đã xoá dòng {hang}.")

    # Người làm: Hưng | Chỉ dùng trong file này
    def xoa_trang_form(self):
        """Đưa các ô nhập về trống."""
        self.o_quan.setCurrentText("")
        self.o_loai.setCurrentText("")
        for o in (self.o_dien_tich, self.o_phong, self.o_tang, self.o_gia, self.o_tuoi, self.o_tien_ich):
            o.setValue(0)

    # Người làm: Hưng | Chỉ dùng trong file này
    def cap_nhat(self, df_moi, thong_diep):
        """Lưu bảng mới, tính lại cột phụ, vẽ lại bảng."""
        du_lieu_chung.df = crud.tinh_lai_cot_phu(df_moi)
        self.lam_moi()
        tien_ich.thong_bao(self, thong_diep)

    # Người làm: Hưng | Dùng bởi: Hảo (main.py)
    def lam_moi(self):
        """Vẽ lại bảng và cập nhật danh sách Quận / Loại hình."""
        df = du_lieu_chung.df
        tien_ich.hien_bang(self.bang, df)
        if df is None:
            return
        for o, cot in ((self.o_quan, "Quan"), (self.o_loai, "LoaiHinh")):
            dang_chon = o.currentText()
            o.clear()
            o.addItems(sorted(df[cot].dropna().astype(str).unique()))
            o.setCurrentText(dang_chon)
