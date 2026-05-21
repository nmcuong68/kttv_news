⚙️ Hướng dẫn cài đặt và Vận hành
Dự án khuyến khích chạy trên môi trường ảo Conda để tránh xung đột thư viện với các hệ thống khác.

1. Khởi tạo môi trường ảo Conda
Mở Terminal hoặc Anaconda Prompt trên máy tính và chạy các lệnh sau:

Bash
# Tạo môi trường ảo mới sử dụng Python 3.10
conda create -n kttv_news python=3.10 -y

# Kích hoạt môi trường ảo
conda activate kttv_news
2. Cài đặt các thư viện phụ thuộc
Di chuyển vào thư mục chứa mã nguồn và tiến hành cài đặt thông qua file requirements.txt:

Bash
cd path/to/kttv_news
pip install -r requirements.txt
3. Vận hành hệ thống
Chạy script chính để lấy danh sách tin mới nhất:

Bash
python main.py
Kết quả đầu ra mẫu:

Plaintext
--- DANH SÁCH TIN KTTV MỚI NHẤT (21/05/2026 10:30) ---
1. TIN DỰ BÁO NẮNG NÓNG
   Link: [https://nchmf.gov.vn/kttv/vi-VN/1/tin-du-bao-nang-nong-post52561.html](https://nchmf.gov.vn/kttv/vi-VN/1/tin-du-bao-nang-nong-post52561.html)
--------------------------------------------------
Nhân viên chọn tin phù hợp, truy cập link để lấy nội dung cho AI soạn bài.
🤖 Quy trình phối hợp sản xuất nội dung (Workflow)
Báo thức: Chạy script main.py để lấy nhanh link bản tin khí tượng tiêu điểm.

Biên tập chuyên sâu: Copy đường link bản tin dán làm dữ liệu đầu vào (Source) cho NotebookLM hoặc mô hình AI.

Phát hành: Sử dụng Prompt chuẩn hóa để AI sinh ra 01 bài đăng Fanpage Cục Khí tượng Thủy văn VNMHA và 01 bản tin ngắn (dưới 250 ký tự) để gửi vào Channel Messenger KTTV Việt Nam.

Bản quyền thuộc về Văn phòng Cục Khí tượng Thủy văn Việt Nam (VNMHA). 
