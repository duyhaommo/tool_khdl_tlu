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
    THU_MUC_RA   -> Thư mục chứa file app xuất ra
    df           -> Bảng ĐANG DÙNG (đã làm sạch nếu đã bấm "Làm sạch")
    da_lam_sach  -> True nếu df đã qua bước làm sạch
"""
import os

# Người làm: Hảo | Dùng bởi: Bảo (ds_dashboard.py)
THU_MUC_GOC = os.path.dirname(os.path.abspath(__file__))
# Người làm: Hảo | Dùng chung: Hảo, Hưng
THU_MUC_RA = os.path.join(THU_MUC_GOC, "ket_qua")

# Người làm: Hảo | Dùng chung: Hảo, Hưng, Dân, Bảo
df = None
# Người làm: Hảo | Dùng chung: Hảo, Hưng, Dân, Bảo
da_lam_sach = False
