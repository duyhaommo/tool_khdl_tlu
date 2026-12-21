"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tien_ich.py
Nhiệm vụ  : Các hàm giao diện dùng chung cho nhiều tab, tránh viết lặp lại.

Các hàm trong file:
    tao_bang()                         -> Tạo QTableWidget chọn cả dòng, không sửa trực tiếp
    hien_bang(bang, df, toi_da)        -> Đổ DataFrame vào QTableWidget
    thong_bao(cha, noi_dung)           -> Hộp thoại thông báo
    bao_loi(cha, noi_dung)             -> Hộp thoại báo lỗi
    thong_bao_nho(cha, noi_dung)       -> Thông báo nhỏ ở thanh trạng thái dưới đáy cửa sổ, tự ẩn sau 8 giây
    can_du_lieu(cha, can_lam_sach)     -> Kiểm tra đã có dữ liệu (đã làm sạch) chưa, báo nếu chưa
"""
from PyQt6.QtWidgets import (QAbstractItemView, QHeaderView, QMainWindow, QMessageBox,
                             QTableWidget, QTableWidgetItem)

import du_lieu_chung


# Người làm: Hảo | Dùng chung: Hảo, Hưng, Dân, Bảo
def tao_bang():
    """Tạo bảng hiển thị: bấm là chọn cả dòng, không cho gõ sửa trong ô."""
    bang = QTableWidget()
    bang.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    bang.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    bang.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    bang.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    return bang


# Người làm: Hảo | Dùng chung: Hảo, Hưng, Dân, Bảo
def hien_bang(bang, df, toi_da=None):
    """Đổ DataFrame vào QTableWidget (toi_da = số dòng tối đa hiển thị, None = tất cả)."""
    if df is None:
        bang.setRowCount(0)
        bang.setColumnCount(0)
        return
    du_lieu = df if toi_da is None else df.head(toi_da)
    bang.setColumnCount(len(du_lieu.columns))
    bang.setHorizontalHeaderLabels([str(c) for c in du_lieu.columns])
    bang.setRowCount(len(du_lieu))
    for i, dong in enumerate(du_lieu.itertuples(index=False)):
        for j, gia_tri in enumerate(dong):
            bang.setItem(i, j, QTableWidgetItem(str(gia_tri)))


# Người làm: Hảo | Dùng bởi: Hưng (tab_crud.py)
def thong_bao(cha, noi_dung):
    """Hiện hộp thoại thông báo."""
    QMessageBox.information(cha, "Thông báo", noi_dung)


# Người làm: Hảo | Dùng chung: Hảo, Hưng, Bảo
def bao_loi(cha, noi_dung):
    """Hiện hộp thoại báo lỗi."""
    QMessageBox.warning(cha, "Lỗi", noi_dung)


# Người làm: Hảo | Dùng bởi: Hưng (khung_nhap_xuat.py)
def thong_bao_nho(cha, noi_dung):
    """Hiện dòng thông báo ở thanh trạng thái (không chặn thao tác như hộp thoại)."""
    cua_so = cha.window()
    if isinstance(cua_so, QMainWindow):
        cua_so.statusBar().showMessage(noi_dung, 8000)


# Người làm: Hảo | Dùng chung: Hưng, Dân, Bảo
def can_du_lieu(cha, can_lam_sach=False):
    """Trả về True nếu đủ điều kiện; nếu chưa thì báo cho người dùng và trả về False."""
    if du_lieu_chung.df is None:
        bao_loi(cha, "Chưa có dữ liệu. Hãy mở file ở tab Dữ liệu.")
        return False
    if can_lam_sach and not du_lieu_chung.da_lam_sach:
        bao_loi(cha, "Dữ liệu chưa được làm sạch. Hãy mở lại file ở tab Dữ liệu.")
        return False
    return True
