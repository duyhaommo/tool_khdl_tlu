"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_du_lieu.py
Nhiệm vụ  : Tab 2 "Dữ liệu" - ghép 3 khung thành một màn hình làm việc với dữ liệu:
                khung_nhap_xuat.py  -> mở file, tự làm sạch
                khung_tim_kiem.py   -> lọc bảng
                khung_thao_tac.py   -> sắp xếp / nhóm & tính / top N trên các căn đang lọc
            Cả 3 khung dùng chung MỘT bảng hiển thị ở dưới cùng.

Luồng dữ liệu trong tab:
    bảng nguồn (sạch hoặc gốc) --lọc--> bang_loc --thao tác--> bang_dang_xem (hiện lên)

Các hàm trong file (thuộc class TabDuLieu):
    __init__()                   -> Ghép 3 khung, nhãn kết quả, nút Xuất, bảng hiển thị
    nguon()                      -> Bảng nguồn: bảng sạch, hoặc bảng gốc nếu đang tick "Xem bảng gốc"
    ap_dung_loc()                -> Lọc bảng nguồn rồi hiện kết quả
    thuc_hien_thao_tac(ham, mo_ta) -> Áp dụng 1 thao tác lên các căn đang lọc rồi hiện kết quả
    hien(df, mo_ta, ban_dau)     -> Hiện 1 bảng lên màn hình kèm dòng mô tả;
                                    bật nút "Về bảng ban đầu" nếu bảng đang xem đã bị lọc / biến đổi
    ve_ban_dau()                 -> Xoá lọc, bỏ thao tác, bỏ "Xem bảng gốc" -> hiện lại toàn bộ bảng sạch
    xuat_bang_dang_xem()         -> Ghi bảng đang hiện ra .csv / .xlsx
    lam_moi()                    -> Nạp lại ô chọn và lọc lại theo dữ liệu mới nhất
"""
import os

from PyQt6.QtWidgets import QFileDialog, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import du_lieu_chung
from giao_dien import tien_ich
from giao_dien.khung_nhap_xuat import KhungNhapXuat
from giao_dien.khung_thao_tac import KhungThaoTac
from giao_dien.khung_tim_kiem import KhungTimKiem
from xu_ly import dau_vao


class TabDuLieu(QWidget):
    def __init__(self):
        super().__init__()
        self.bang_loc = None
        self.bang_dang_xem = None

        self.khung_nhap_xuat = KhungNhapXuat(khi_thay_doi=self.lam_moi)
        self.khung_tim_kiem = KhungTimKiem(khi_loc=self.ap_dung_loc)
        self.khung_thao_tac = KhungThaoTac(khi_thao_tac=self.thuc_hien_thao_tac)

        self.nhan = QLabel("")
        self.nut_ban_dau = QPushButton("⟲  Về bảng ban đầu")
        self.nut_ban_dau.setToolTip("Xoá mọi bộ lọc và thao tác, hiện lại toàn bộ bảng đã làm sạch")
        self.nut_ban_dau.clicked.connect(self.ve_ban_dau)
        self.nut_ban_dau.setEnabled(False)
        nut_xuat = QPushButton("Xuất bảng đang xem (CSV / Excel)")
        nut_xuat.clicked.connect(self.xuat_bang_dang_xem)
        hang = QHBoxLayout()
        hang.addWidget(self.nhan, 1)
        hang.addWidget(self.nut_ban_dau)
        hang.addWidget(nut_xuat)

        self.bang = tien_ich.tao_bang()

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addWidget(self.khung_nhap_xuat)
        bo_cuc.addWidget(self.khung_tim_kiem)
        bo_cuc.addWidget(self.khung_thao_tac)
        bo_cuc.addLayout(hang)
        bo_cuc.addWidget(self.bang, 1)

    def nguon(self):
        """Bảng sạch, hoặc bảng gốc nếu đang tick 'Xem bảng gốc'."""
        if self.khung_nhap_xuat.xem_bang_goc():
            return du_lieu_chung.df_goc
        return du_lieu_chung.df

    def ap_dung_loc(self):
        """Lọc bảng nguồn theo khung Tìm kiếm rồi hiện."""
        nguon = self.nguon()
        if nguon is None:
            return
        self.bang_loc = self.khung_tim_kiem.loc(nguon)
        xem_goc = self.khung_nhap_xuat.xem_bang_goc()
        loai_bang = "bảng GỐC chưa làm sạch" if xem_goc else "bảng đã làm sạch"
        ban_dau = not xem_goc and not self.khung_tim_kiem.dang_loc()
        self.hien(self.bang_loc, f"Đang xem {len(self.bang_loc)} / {len(nguon)} căn ({loai_bang})",
                  ban_dau)

    def thuc_hien_thao_tac(self, ham, mo_ta):
        """Áp dụng thao tác lên các căn đang lọc."""
        if self.bang_loc is None:
            tien_ich.bao_loi(self, "Chưa có dữ liệu. Hãy mở file trước.")
            return
        self.hien(ham(self.bang_loc), f"{mo_ta}  -  tính trên {len(self.bang_loc)} căn đang lọc",
                  ban_dau=False)

    def hien(self, df, mo_ta, ban_dau=True):
        """Hiện bảng (tối đa 1000 dòng cho nhanh) và dòng mô tả.
        ban_dau=False nghĩa là bảng đang xem đã khác bảng ban đầu -> bật nút quay về."""
        self.bang_dang_xem = df
        self.nhan.setText(mo_ta)
        self.nut_ban_dau.setEnabled(not ban_dau)
        tien_ich.hien_bang(self.bang, df, toi_da=1000)

    def ve_ban_dau(self):
        """Xoá lọc, bỏ kết quả thao tác, quay về bảng sạch đầy đủ."""
        self.khung_tim_kiem.dat_lai_o()
        if self.khung_nhap_xuat.xem_bang_goc():
            self.khung_nhap_xuat.o_xem_goc.setChecked(False)   # tự gọi lam_moi -> lọc lại
        else:
            self.ap_dung_loc()
        tien_ich.thong_bao_nho(self, "Đã quay về bảng ban đầu.")

    def xuat_bang_dang_xem(self):
        """Ghi đúng bảng đang hiện (đã lọc / sắp xếp / nhóm) ra file."""
        if self.bang_dang_xem is None or len(self.bang_dang_xem) == 0:
            tien_ich.bao_loi(self, "Chưa có bảng để xuất.")
            return
        duong_dan, _ = QFileDialog.getSaveFileName(
            self, "Lưu file", os.path.join(du_lieu_chung.THU_MUC_RA, "gia_nha_ket_qua.csv"),
            "CSV (*.csv);;Excel (*.xlsx)")
        if duong_dan:
            dau_vao.ghi_file(self.bang_dang_xem, duong_dan)
            tien_ich.thong_bao_nho(self, f"Đã lưu: {duong_dan}")

    def lam_moi(self):
        """Gọi khi mở file mới, đổi bảng gốc/sạch, hoặc quay lại tab sau khi CRUD."""
        nguon = self.nguon()
        if nguon is None:
            return
        self.khung_tim_kiem.cap_nhat_quan(nguon)
        self.khung_thao_tac.cap_nhat_cot(nguon)
        self.ap_dung_loc()
