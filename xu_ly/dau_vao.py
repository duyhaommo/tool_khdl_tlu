"""
Người làm : Người B (Nguyễn Viết Hưng)
File      : xu_ly/dau_vao.py
Nhiệm vụ  : Thu thập dữ liệu (giai đoạn Đầu vào).
            Đọc dữ liệu giá nhà từ file vào DataFrame, và ghi DataFrame ra file.

Các hàm trong file:
    doc_file(duong_dan)        -> Đọc file .csv hoặc .xlsx, trả về DataFrame
    ghi_file(df, duong_dan)    -> Ghi DataFrame ra file .csv hoặc .xlsx

Cột dữ liệu chuẩn của nhóm:
    Quan        : Quận (chuỗi)
    LoaiHinh    : Chung cư / Nhà riêng / Nhà mặt phố (chuỗi)
    DienTich    : Diện tích, m² (số)
    SoPhongNgu  : Số phòng ngủ (số)
    SoTang      : Số tầng (số)
    Gia         : Giá bán, tỷ đồng (số)

Ghi chú: file du_lieu/gia_nha_ha_noi.csv hiện là DỮ LIỆU MẪU để app chạy được.
         Người B thay bằng dữ liệu thật thu thập được, giữ đúng tên cột ở trên.
"""
import os
import pandas as pd


def doc_file(duong_dan):
    """Đọc file .csv hoặc .xlsx tuỳ theo đuôi file, trả về DataFrame."""
    duoi = os.path.splitext(duong_dan)[1].lower()
    if duoi == ".csv":
        return pd.read_csv(duong_dan, encoding="utf-8-sig")
    if duoi in (".xlsx", ".xls"):
        return pd.read_excel(duong_dan)
    raise ValueError(f"Không hỗ trợ đuôi file: {duoi}")


def ghi_file(df, duong_dan):
    """Ghi DataFrame ra .csv (utf-8-sig để Excel đọc đúng tiếng Việt) hoặc .xlsx."""
    duoi = os.path.splitext(duong_dan)[1].lower()
    if duoi == ".csv":
        df.to_csv(duong_dan, index=False, encoding="utf-8-sig")
    elif duoi == ".xlsx":
        df.to_excel(duong_dan, index=False)
    else:
        raise ValueError(f"Không hỗ trợ đuôi file: {duoi}")


# Chạy thử riêng file này: python -m xu_ly.dau_vao
if __name__ == "__main__":
    bang = doc_file("du_lieu/gia_nha_ha_noi.csv")
    print(bang.head())
    bang.info()
