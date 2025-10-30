conda activate faceenv
D:
cd PythonDA
python app.py

# Đồ án này sử dụng phương pháp nhận diện khuôn mặt dựa trên Machine Learning

# Cụ thể: Trích xuất đặc trưng khuôn mặt (face embeddings) bằng mô hình học sâu (deep learning),

# lưu vector đặc trưng và thông tin người dùng, so sánh để nhận diện danh tính.

# Pipeline: Tiền xử lý ảnh → Trích xuất embeddings → Lưu dữ liệu → So sánh khi nhận diện.

# Đây là ứng dụng machine learning với mô hình đã huấn luyện sẵn (pre-trained model).

#

# Các mô hình phổ biến dùng cho nhận diện khuôn mặt:

# - Deep learning: FaceNet, VGGFace, ArcFace, Dlib ResNet, OpenFace, DeepFace, MobileFaceNet...

# - Machine learning truyền thống: Eigenfaces, Fisherfaces, Local Binary Patterns (LBPH), SVM, KNN...

# Trong đồ án này, bạn dùng mô hình deep learning (ResNet của dlib hoặc FaceNet/ArcFace qua thư viện face_recognition).

# Các mô hình này đều trích xuất vector đặc trưng (embeddings) để so sánh và nhận diện.

# Trình tự hoạt động hệ thống nhận diện khuôn mặt

# Quy trình hoạt động hệ thống nhận diện khuôn mặt

## 1. Đăng ký tài khoản & đăng nhập

- Người dùng đăng ký tài khoản mới qua giao diện web (`register.py`).
- Đăng nhập vào hệ thống qua form (`login.py`). Thông tin xác thực lưu trong PostgreSQL.

## 2. Thêm người dùng mới

- Truy cập chức năng thêm người (`add_user.py`), nhập thông tin cá nhân.
- Hệ thống mở webcam, chụp và lưu nhiều ảnh vào `dataset/<ten_nguoi>/`.
- Cập nhật thông tin vào `labels.json`.
- Chạy `update_single_embedding.py` để tạo embeddings cho người mới, lưu vào `encodings.pkl`.

## 3. Chuẩn hóa dữ liệu nhận diện

- Chạy `prepare_embeddings.py` để tạo lại toàn bộ embeddings từ dataset (nếu cần).
- Chạy `clean_encodings.py` để loại bỏ embeddings của người đã xóa khỏi dataset.

## 4. Nhận diện khuôn mặt

- Nhận diện từ ảnh upload (`recognize.py`) hoặc realtime webcam (`webcam_recognize.py`).
- Hệ thống sử dụng YOLOv8 để phát hiện khuôn mặt, sau đó dùng `face_recognition` để trích xuất embeddings và so sánh với dữ liệu đã lưu.
- Kết quả nhận diện hiển thị trên giao diện web, đồng thời ghi lịch sử vào PostgreSQL (`history_db_recognition.py`).

## 5. Quản lý lịch sử nhận diện

- Xem lịch sử nhận diện qua dashboard (`dashboard.py`, `history.py`).
- Có thể xuất lịch sử ra file Excel.

## 6. Đăng xuất

- Người dùng có thể đăng xuất khỏi hệ thống (`logout.py`).

---

# Cấu trúc thư mục dự án

PythonDA/
├── app.py # Khởi động Flask app, đăng ký các chức năng (Blueprint)
├── home.py # Trang chủ, điều hướng đăng nhập/dashboard
├── login.py # Đăng nhập hệ thống (PostgreSQL)
├── register.py # Đăng ký tài khoản mới
├── logout.py # Đăng xuất
├── dashboard.py # Dashboard thống kê, quản lý
├── add_user.py # Thêm người dùng mới, chụp ảnh webcam
├── capture_images.py # Chụp ảnh khuôn mặt từ webcam (hỗ trợ add_user)
├── labels.json # Lưu thông tin người dùng (metadata)
├── dataset/ # Ảnh dữ liệu từng người (tạo khi thêm user)
│ └── <user_folder>/ # Thư mục ảnh của từng người
├── prepare_embeddings.py # Tạo embeddings cho toàn bộ dataset (dùng khi cập nhật lớn)
├── update_single_embedding.py # Cập nhật embeddings cho từng người mới
├── clean_encodings.py # Làm sạch embeddings khi xóa người
├── recognize.py # Nhận diện khuôn mặt từ ảnh upload
├── webcam_recognize.py # Nhận diện realtime từ webcam
├── yolov8n-face.pt # Model nhận diện khuôn mặt (YOLOv8)
├── history_db_recognition.py # Quản lý lịch sử nhận diện trong DB (PostgreSQL)
├── history.py # Xem, xuất lịch sử nhận diện
├── connect_postgres.py # Kết nối cơ sở dữ liệu PostgreSQL
├── create_recognition_history.sql # Tạo bảng lịch sử nhận diện (DB script)
├── templates/ # Thư mục chứa các file HTML giao diện web
│ ├── capture_user.html # Giao diện chụp ảnh người dùng
│ ├── dashboard.html # Giao diện dashboard
│ ├── history.html # Giao diện lịch sử nhận diện
│ ├── home.html # Giao diện trang chủ
│ ├── login.html # Giao diện đăng nhập
│ ├── recognize.html # Giao diện nhận diện từ ảnh
│ ├── register.html # Giao diện đăng ký
│ └── webcam.html # Giao diện nhận diện webcam
├── uploads/ # Ảnh upload từ web để nhận diện
├── outputs/ # Ảnh kết quả nhận diện (có khung tên)
└── **pycache**/ # File cache Python
