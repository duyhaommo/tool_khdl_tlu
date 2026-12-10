# Lab_Btlkhdl - Phân tích & Dự đoán Giá nhà Hà Nội (Nhóm 01)

Ứng dụng desktop (Python + PyQt6) để nhập, làm sạch, phân tích, trực quan hoá và dự đoán giá nhà Hà Nội,
kèm dashboard Tableau mở ngay trong app.

## Phân công công việc

| Người | Phần việc | File phụ trách |
|---|---|---|
| **A - Lê Duy Hảo** | **App (giao diện):** bảng dữ liệu, Import / Export, tìm kiếm & lọc, biểu đồ trong app, form dự đoán giá | `main.py`, `du_lieu_chung.py`, toàn bộ `giao_dien/` |
| **B - Nguyễn Viết Hưng** | **Đầu vào:** thu thập dữ liệu, làm sạch & chuẩn hoá, CRUD | `xu_ly/dau_vao.py`, `xu_ly/lam_sach.py`, `xu_ly/crud.py`, file trong `du_lieu/` |
| **C - Đỗ Văn Dân** | **Giữa:** phân loại, thống kê & phân tích, trực quan hoá (≥ 5 loại biểu đồ) | `xu_ly/phan_loai.py`, `xu_ly/thong_ke.py`, `xu_ly/truc_quan_hoa.py`, `xu_ly/tim_kiem.py`, `xu_ly/thao_tac.py` |
| **D - Nguyễn Chí Bảo** | **Đầu cuối:** dự đoán giá, dashboard Tableau + kết nối vào app, đóng gói (PyInstaller) + phát hành, kiểm thử | `xu_ly/du_doan_gia.py`, `xu_ly/xuat_tableau.py`, `xu_ly/ds_dashboard.py` |

Đầu mỗi file có khối ghi chú: người làm, file làm gì, từng hàm làm gì.
Chi tiết kiến trúc, từng hàm, cách mở rộng, cách gỡ lỗi: xem **Tài liệu kỹ thuật** (`TaiLieuKyThuat_App_Nhom01.docx`).

## 5 tab của app

| Tab | File giao diện | Gọi logic ở `xu_ly/` |
|---|---|---|
| 1. Trang chủ | `tab_trang_chu.py` | Giới thiệu đề tài, giải thích các tab, thành viên |
| 2. Dữ liệu | `tab_du_lieu.py` ghép `khung_nhap_xuat.py`, `khung_tim_kiem.py`, `khung_thao_tac.py` | `dau_vao`, `lam_sach` (tự chạy khi mở file), `phan_loai`, `tim_kiem`, `thao_tac` |
| 3. Quản lý (CRUD) | `tab_crud.py` | `crud` |
| 4. Phân tích & Dự đoán | `tab_phan_tich.py` ghép 3 tab con `tab_thong_ke.py`, `tab_bieu_do.py`, `tab_du_doan.py` | `thong_ke`, `truc_quan_hoa`, `du_doan_gia` |
| 5. Dashboard Tableau | `tab_dashboard.py` | `xuat_tableau`, `ds_dashboard` + trình duyệt Chromium trong app |

## Cấu trúc thư mục

```
Lab_Btlkhdl/
├── main.py              # chạy app, ghép 5 tab, bắt lỗi chung
├── du_lieu_chung.py     # dữ liệu dùng chung giữa các tab (df_goc, df)
├── requirements.txt
├── giao_dien/           # TẦNG GIAO DIỆN - mỗi file = 1 tab / 1 khung
├── xu_ly/               # TẦNG XỬ LÝ - pandas / matplotlib, KHÔNG import PyQt6
├── du_lieu/             # file đầu vào + danh_sach_dashboard.json
└── ket_qua/             # file app xuất ra
```

Luồng dữ liệu: `file CSV/Excel → dau_vao → lam_sach → phan_loai → du_lieu_chung.df → các tab`.

## Cài đặt và chạy

```bash
cd Lab_Btlkhdl
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Chạy thử riêng phần của mình (không cần mở app)

Đứng trong thư mục `Lab_Btlkhdl`:

```bash
python -m xu_ly.dau_vao        # B
python -m xu_ly.lam_sach       # B
python -m xu_ly.phan_loai      # C
python -m xu_ly.thong_ke       # C
python -m xu_ly.truc_quan_hoa  # C
python -m xu_ly.du_doan_gia    # D
```

Phải dùng `python -m xu_ly.ten_file` (không phải `python xu_ly/ten_file.py`),
vì các file import lẫn nhau theo dạng `from xu_ly import ...`.

## Dữ liệu

- Cột bắt buộc: `Quan, LoaiHinh, DienTich, SoPhongNgu, SoTang, Gia` (giá tính bằng tỷ đồng).
- App tự tính thêm: `GiaM2` (triệu/m²), `PhanKhuc` (Bình dân / Trung cấp / Cao cấp / Hạng sang), `KhuVuc` (Trung tâm / Mở rộng).
- `du_lieu/gia_nha_ha_noi.csv`: dữ liệu mẫu mở sẵn (312 dòng, có 12 dòng lỗi cài sẵn để thử làm sạch).
- `du_lieu/gia_nha_mau_ban_1.csv`, `gia_nha_mau_ban_2.csv`: dữ liệu bẩn hơn để kiểm thử làm sạch.

## Dự đoán giá

```
giá/m² sau n năm = trung vị giá/m² của quận × (1 + r)^n
```

`r` mặc định 4,57%/năm (CPI bình quân 10 tháng 2026, Cục Thống kê), sửa được trên app.
Có thể chọn loại hình (chung cư / nhà riêng / nhà mặt phố) để không bị lẫn giá.

## Dashboard Tableau

- Tab 5 có nút xuất `ket_qua/gia_nha_tableau.csv` để tải lên Tableau Public.
- Danh sách link dashboard lưu ở `du_lieu/danh_sach_dashboard.json`, **thêm / sửa / xoá ngay trong app**
  (link dán vào được tự chuẩn hoá từ `/authoring/` sang `/views/`).
- Muốn chỉnh sửa dashboard (Web Authoring) thì bấm **"Mở bằng Chrome ngoài"**.

## Quy tắc chung cho cả nhóm

1. **Không đổi tên cột** trong file dữ liệu. Muốn thêm cột thì báo cả nhóm.
2. **Không đổi tên hàm** đã có - app đang gọi các hàm này. Muốn thêm hàm thì cứ thêm.
3. File trong `xu_ly/` **không import PyQt6**.
4. Hàm xử lý nhận `df` và **trả về df mới**, không sửa trực tiếp vào bảng được truyền vào.
5. Đọc dữ liệu chung bằng `import du_lieu_chung` rồi dùng `du_lieu_chung.df`
   (không dùng `from du_lieu_chung import df`).
6. Mỗi tab phải có hàm `lam_moi()` - `main.py` gọi khi chuyển tới tab.

## Đóng gói và phát hành (D)

```bash
pip install pyinstaller
pyinstaller main.py --name "GiaNhaHaNoi" --windowed --add-data "du_lieu:du_lieu"
```

- Kết quả trong `dist/`: Mac ra `GiaNhaHaNoi.app`, Windows ra `GiaNhaHaNoi/GiaNhaHaNoi.exe`.
- Máy nào đóng gói cho máy đó: muốn có `.exe` phải chạy lệnh trên **máy Windows**
  (trên Windows viết `"du_lieu;du_lieu"`).
- Bản đóng gói nặng khoảng 300-500 MB (do PyQt6-WebEngine), bình thường.
- Sau khi đóng gói, thử **xuất file** và **thêm link dashboard**. Nếu không ghi được, sửa `THU_MUC_GOC`
  trong `du_lieu_chung.py` để dùng `os.path.dirname(sys.executable)` khi `getattr(sys, "frozen", False)`
  và đặt thư mục `du_lieu/` cạnh file chạy.
- Phát hành: nén thư mục trong `dist/` thành `.zip`, đăng lên GitHub Releases hoặc Google Drive.

## Lỗi thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| `ModuleNotFoundError: No module named 'PyQt6'` / `pandas` | Chưa bật `.venv`: `source .venv/bin/activate`; trong VS Code chọn interpreter `.venv` |
| `ModuleNotFoundError: No module named 'xu_ly'` | Đứng ở thư mục `Lab_Btlkhdl`, chạy `python -m xu_ly.ten_file` |
| `KeyError: 'Gia'` | File dữ liệu sai tên cột |
| Chạy app không thấy cửa sổ (Mac) | Cửa sổ nằm sau VS Code: `Cmd + Tab` |
| Terminal in `Release of profile requested...` khi tắt app | Cảnh báo của QtWebEngine, vô hại |
| Tableau báo `Unexpected Error` trong app | Đóng hộp lỗi làm tiếp, hoặc "Mở bằng Chrome ngoài" |

Lỗi Python trong app không làm tắt app: hộp thoại báo lỗi, chi tiết (traceback) in ra Terminal.
