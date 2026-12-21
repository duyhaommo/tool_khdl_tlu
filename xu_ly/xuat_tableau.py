"""
Người làm : Người D (Nguyễn Chí Bảo)
File      : xu_ly/xuat_tableau.py
Nhiệm vụ  : Chuẩn bị dữ liệu cho dashboard Tableau (giai đoạn Đầu cuối).

Quy trình dashboard của nhóm:
    1. App gọi xuat_cho_tableau() -> ra file ket_qua/gia_nha_tableau.csv
    2. Người D mở Tableau Public, nạp file csv đó, dựng dashboard
    3. Đăng dashboard lên Tableau Public, lấy link
    4. Dán link vào LINK_DASHBOARD bên dưới -> đây là dashboard MẶC ĐỊNH của app.
       Người dùng còn thêm / sửa / xoá nhiều link khác ngay trong tab Dashboard
       (lưu ở du_lieu/danh_sach_dashboard.json, xem xu_ly/ds_dashboard.py)

Các hàm trong file:
    xuat_cho_tableau(df, duong_dan)  -> Ghi file csv với tên cột tiếng Việt có dấu,
                                         để dashboard Tableau hiện tiêu đề dễ đọc

Biến:
    LINK_DASHBOARD  -> Link dashboard mặc định của nhóm, chỉ dùng lần đầu chạy app
                       để tạo file danh_sach_dashboard.json
"""
# Link XEM dashboard (dạng /views/...), không dùng link /authoring/... vì đó là trang chỉnh sửa.
# ":showVizHome=no" -> chỉ hiện dashboard, bỏ phần giới thiệu của trang Tableau Public.
LINK_DASHBOARD = "https://public.tableau.com/views/GianhaHaNoi-Nhom01/Dashboard1?:showVizHome=no"

TEN_COT_DEP = {
    "Quan": "Quận", "LoaiHinh": "Loại hình", "DienTich": "Diện tích (m²)",
    "SoPhongNgu": "Số phòng ngủ", "SoTang": "Số tầng", "Gia": "Giá (tỷ)",
    "GiaM2": "Giá/m² (triệu)", "PhanKhuc": "Phân khúc", "KhuVuc": "Khu vực",
}


# Người làm: Bảo | Hiện chưa file nào gọi
def xuat_cho_tableau(df, duong_dan):
    """Đổi tên cột cho dễ đọc rồi ghi csv utf-8-sig cho Tableau."""
    df.rename(columns=TEN_COT_DEP).to_csv(duong_dan, index=False, encoding="utf-8-sig")
