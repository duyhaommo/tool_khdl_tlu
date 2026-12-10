"""
Người làm : Người A (Lê Duy Hảo)
File      : giao_dien/tab_trang_chu.py
Nhiệm vụ  : Tab 1 "Trang chủ" - giới thiệu đề tài và nhóm,
            và phần giải thích từng tab làm gì / giải quyết vấn đề gì.

Các biến:
    THANH_VIEN   -> Danh sách (tên, phần việc) - sửa ở đây khi nhóm chốt phân công
    CAC_TAB      -> Nội dung giải thích từng tab: (tên tab, danh sách việc làm được, vấn đề giải quyết)

Các hàm trong file (thuộc class TabTrangChu):
    __init__()          -> Ghép tiêu đề, phần giải thích các tab, thành viên
                           (đặt trong vùng cuộn để màn hình nhỏ vẫn xem hết)
    tao_the_tab(...)    -> Tạo 1 thẻ giải thích cho 1 tab
    lam_moi()           -> Trang chủ không phụ thuộc dữ liệu nên không cần làm gì
"""
from PyQt6.QtWidgets import (QFrame, QGridLayout, QGroupBox, QHBoxLayout, QLabel, QScrollArea,
                             QVBoxLayout, QWidget)


THANH_VIEN = [
    ("Lê Duy Hảo", "A · Giao diện ứng dụng"),
    ("Nguyễn Viết Hưng", "B · Thu thập, làm sạch dữ liệu, CRUD"),
    ("Đỗ Văn Dân", "C · Phân loại, thống kê, trực quan hoá, tìm kiếm"),
    ("Nguyễn Chí Bảo", "D · Dự đoán giá, Tableau, đóng gói, kiểm thử"),
]

CAC_TAB = [
    ("2 · Dữ liệu",
     ["Mở file CSV / Excel, app <b>tự động làm sạch</b> (bỏ dòng trùng, thiếu, sai kiểu, "
      "giá trị vô lý) và báo đã loại bao nhiêu dòng",
      "Tick <i>Xem bảng gốc</i> để đối chiếu trước và sau khi làm sạch",
      "Tìm theo từ khoá, lọc theo quận và khoảng giá",
      "Sắp xếp, nhóm & tính (trung bình, trung vị, đếm...), lấy top N căn",
      "Xuất đúng bảng đang xem ra CSV / Excel"],
     "Dữ liệu thu thập về luôn lẫn lỗi và quá dài để đọc. Tab này làm sạch dữ liệu "
     "và giúp tìm nhanh đúng những căn cần quan tâm."),
    ("3 · Quản lý (CRUD)",
     ["Bấm một dòng để đưa thông tin căn nhà lên form",
      "Thêm căn mới, sửa, xoá (có hỏi lại trước khi xoá)",
      "Chặn dữ liệu nhập vô lý: diện tích hoặc giá bằng 0, thiếu quận"],
     "Cập nhật dữ liệu khi có căn mới rao bán hoặc phát hiện nhập sai, "
     "không phải mở file ra sửa bằng tay."),
    ("4 · Phân tích & Dự đoán",
     ["<b>Thống kê:</b> bảng số liệu theo quận, loại hình, phân khúc, khu vực "
      "+ nhận xét viết thành câu",
      "<b>Biểu đồ:</b> 6 loại (histogram, cột, scatter, tròn, box, heatmap)",
      "<b>Dự đoán giá:</b> giá đất/m² sắp tới của từng quận = trung vị giá/m² hiện tại "
      "× tỷ lệ mất giá tiền Việt mỗi năm"],
     "Trả lời các câu hỏi của người mua nhà: quận nào đắt / rẻ, loại hình nào vừa túi tiền, "
     "căn đang xem có bị hét giá không."),
    ("5 · Dashboard Tableau",
     ["Trình duyệt Chromium nằm ngay trong app, giữ đăng nhập Tableau cho lần sau",
      "Xuất file CSV cho Tableau, tải lên Tableau Public ngay trong tab",
      "Xem dashboard của nhóm; file tải về được lưu vào thư mục ket_qua"],
     "Trình bày kết quả bằng dashboard tương tác, chia sẻ được cho người "
     "không cài app chỉ bằng một đường link."),
]


class TabTrangChu(QWidget):
    def __init__(self):
        super().__init__()
        tieu_de = QLabel("Phân tích & Dự đoán Giá nhà Hà Nội")
        tieu_de.setStyleSheet("font-size: 26px; font-weight: bold;")
        phu_de = QLabel("Bài tập lớn học phần Lập trình Khoa học dữ liệu  ·  Nhóm 01  ·  "
                        "GV: Nguyễn Hùng Cường")
        phu_de.setStyleSheet("font-size: 14px; color: gray;")

        # Giải thích các tab: lưới 2 x 2
        khung_tab = QGroupBox("Các tab trong app làm gì")
        luoi = QGridLayout(khung_tab)
        for i, (ten, viec, van_de) in enumerate(CAC_TAB):
            luoi.addWidget(self.tao_the_tab(ten, viec, van_de), i // 2, i % 2)

        # Thành viên
        khung_tv = QGroupBox("Thành viên nhóm")
        bo_cuc_tv = QGridLayout(khung_tv)            # 2 cột x 2 hàng
        for i, (ten, viec) in enumerate(THANH_VIEN):
            bo_cuc_tv.addWidget(QLabel(f"• <b>{ten}</b>" + (f"  -  {viec}" if viec else "")), i // 2, i % 2)

        # Ghép tất cả vào một vùng cuộn
        noi_dung = QWidget()
        bo_cuc = QVBoxLayout(noi_dung)
        bo_cuc.setContentsMargins(30, 24, 30, 24)
        bo_cuc.addWidget(tieu_de)
        bo_cuc.addWidget(phu_de)
        bo_cuc.addSpacing(14)
        bo_cuc.addWidget(khung_tab)
        bo_cuc.addWidget(khung_tv)
        bo_cuc.addStretch()

        vung_cuon = QScrollArea()
        vung_cuon.setWidgetResizable(True)
        vung_cuon.setFrameShape(QFrame.Shape.NoFrame)
        vung_cuon.setWidget(noi_dung)
        bo_cuc_ngoai = QVBoxLayout(self)
        bo_cuc_ngoai.setContentsMargins(0, 0, 0, 0)
        bo_cuc_ngoai.addWidget(vung_cuon)

    def tao_the_tab(self, ten, viec, van_de):
        """1 thẻ: tên tab, danh sách việc làm được, và dòng 'Giải quyết' ở cuối."""
        the = QFrame()
        the.setStyleSheet("QFrame { border: 1px solid #999; border-radius: 10px; }"
                          "QLabel { border: none; }")
        nhan_ten = QLabel(ten)
        nhan_ten.setStyleSheet("font-size: 16px; font-weight: bold;")
        danh_sach = "".join(f"<li>{v}</li>" for v in viec)
        nhan_viec = QLabel(f"<ul style='margin-left:-20px'>{danh_sach}</ul>")
        nhan_viec.setWordWrap(True)
        nhan_van_de = QLabel(f"<b>Giải quyết:</b> {van_de}")
        nhan_van_de.setWordWrap(True)
        bo_cuc = QVBoxLayout(the)
        bo_cuc.addWidget(nhan_ten)
        bo_cuc.addWidget(nhan_viec)
        bo_cuc.addWidget(nhan_van_de)
        bo_cuc.addStretch()
        return the

    def lam_moi(self):
        """Trang chủ chỉ có nội dung giới thiệu cố định, không cần cập nhật."""
        pass
