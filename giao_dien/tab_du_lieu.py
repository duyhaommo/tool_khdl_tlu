"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_du_lieu.py
Nhiệm vụ  : Tab 2 "Dữ liệu" - ghép 3 khung thành một màn hình làm việc với dữ liệu:
                khung_nhap_xuat.py  -> mở file, tự làm sạch
                khung_tim_kiem.py   -> lọc bảng
                khung_thao_tac.py   -> sắp xếp các căn đang lọc
            Cả 3 khung dùng chung MỘT bảng hiển thị ở dưới cùng.

Luồng dữ liệu trong tab:
    bảng sạch --lọc--> bang_loc --thao tác--> bang_dang_xem (hiện lên)
    Bấm "Bỏ lọc" là lọc lại từ bảng sạch -> quay về bảng ban đầu.

Các hàm trong file (thuộc class TabDuLieu):
    __init__()                   -> Ghép 3 khung, nhãn kết quả, bảng hiển thị
    ap_dung_loc()                -> Lọc bảng sạch rồi hiện kết quả
    thuc_hien_thao_tac(ham, mo_ta) -> Sắp xếp các căn đang lọc rồi hiện kết quả
    hien(df, mo_ta)              -> Hiện 1 bảng lên màn hình kèm dòng mô tả
    lam_moi()                    -> Nạp lại ô chọn và lọc lại theo dữ liệu mới nhất
"""
from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget

import du_lieu_chung
from giao_dien import tien_ich
from giao_dien.khung_nhap_xuat import KhungNhapXuat
from giao_dien.khung_thao_tac import KhungThaoTac
from giao_dien.khung_tim_kiem import KhungTimKiem


# Người làm: Hảo | Dùng bởi: Hảo (main.py)
class TabDuLieu(QWidget):
    def __init__(self):
        super().__init__()
        self.bang_loc = None
        self.bang_dang_xem = None

        self.khung_nhap_xuat = KhungNhapXuat(khi_thay_doi=self.lam_moi,
                                             lay_bang_dang_xem=lambda: self.bang_dang_xem)
        self.khung_tim_kiem = KhungTimKiem(khi_loc=self.ap_dung_loc)
        self.khung_thao_tac = KhungThaoTac(khi_thao_tac=self.thuc_hien_thao_tac)

        self.nhan = QLabel("")

        self.bang = tien_ich.tao_bang()

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addWidget(self.khung_nhap_xuat)
        bo_cuc.addWidget(self.khung_tim_kiem)
        bo_cuc.addWidget(self.khung_thao_tac)
        bo_cuc.addWidget(self.nhan)
        bo_cuc.addWidget(self.bang, 1)

    # Người làm: Hảo | Dùng bởi: Dân (khung_tim_kiem.py)
    def ap_dung_loc(self):
        """Lọc bảng sạch theo khung Tìm kiếm rồi hiện."""
        df = du_lieu_chung.df
        if df is None:
            return
        self.bang_loc = self.khung_tim_kiem.loc(df)
        self.hien(self.bang_loc, f"Đang xem {len(self.bang_loc)} / {len(df)} căn")

    # Người làm: Hảo | Dùng bởi: Hưng (khung_thao_tac.py)
    def thuc_hien_thao_tac(self, ham, mo_ta):
        """Áp dụng thao tác lên các căn đang lọc."""
        if self.bang_loc is None:
            tien_ich.bao_loi(self, "Chưa có dữ liệu. Hãy mở file trước.")
            return
        self.hien(ham(self.bang_loc), f"{mo_ta}  -  tính trên {len(self.bang_loc)} căn đang lọc")

    # Người làm: Hảo | Chỉ dùng trong file này
    def hien(self, df, mo_ta):
        """Hiện bảng (tối đa 1000 dòng cho nhanh) và dòng mô tả."""
        self.bang_dang_xem = df
        self.nhan.setText(mo_ta)
        tien_ich.hien_bang(self.bang, df, toi_da=1000)

    # Người làm: Hảo | Dùng chung: Hảo, Hưng
    def lam_moi(self):
        """Gọi khi mở file mới, hoặc quay lại tab sau khi CRUD."""
        df = du_lieu_chung.df
        if df is None:
            return
        self.khung_tim_kiem.cap_nhat_quan(df)
        self.khung_thao_tac.cap_nhat_cot(df)
        self.ap_dung_loc()
