"""
Người làm : Người A (Lê Duy Hảo)
File      : du_lieu_chung.py
Nhiệm vụ  : Nơi giữ dữ liệu DÙNG CHUNG giữa các tab của app.
            Tab nào đọc / sửa dữ liệu thì ghi vào đây, tab khác đọc ra từ đây.

Cách dùng ĐÚNG:
    import du_lieu_chung
    du_lieu_chung.df = ...            # ghi
    bang = du_lieu_chung.df           # đọc

Cách dùng SAI (đừng viết):
    from du_lieu_chung import df      # chỉ lấy bản sao tên biến lúc import,
                                      # tab khác cập nhật thì ở đây vẫn thấy giá trị cũ

Các biến trong file:
    THU_MUC_GOC  -> Đường dẫn thư mục Lab_Btlkhdl
    FILE_MAU     -> File dữ liệu mẫu mở sẵn khi chạy app
    THU_MUC_RA   -> Thư mục chứa file app xuất ra
    df_goc       -> Bảng vừa đọc từ file, chưa làm sạch
    df           -> Bảng ĐANG DÙNG (đã làm sạch nếu đã bấm "Làm sạch")
    mo_hinh      -> Mô hình dự đoán giá sau khi huấn luyện
    da_lam_sach  -> True nếu df đã qua bước làm sạch
"""
import os

THU_MUC_GOC = os.path.dirname(os.path.abspath(__file__))
FILE_MAU = os.path.join(THU_MUC_GOC, "du_lieu", "gia_nha_ha_noi.csv")
THU_MUC_RA = os.path.join(THU_MUC_GOC, "ket_qua")

df_goc = None
df = None
mo_hinh = None
da_lam_sach = False
