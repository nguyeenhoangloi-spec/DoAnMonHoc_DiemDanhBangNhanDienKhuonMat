# Import Flask và các module cần thiết
from flask import Flask, redirect  # Flask web framework

# Import các Blueprint (module chức năng) của ứng dụng
from home import home_bp                # Blueprint cho trang chủ
from dashboard import dashboard_bp      # Blueprint cho dashboard quản trị
from login import login_bp              # Blueprint cho chức năng đăng nhập
from logout import logout_bp            # Blueprint cho chức năng đăng xuất
from register import register_bp        # Blueprint cho chức năng đăng ký tài khoản
from add_user import add_user_bp        # Blueprint cho chức năng thêm người dùng mới
from recognize import recognize_bp      # Blueprint cho chức năng nhận diện khuôn mặt
from webcam_recognize import webcam_bp  # Blueprint cho chức năng nhận diện qua webcam
from history import history_bp          # Blueprint cho chức năng xem lịch sử nhận diện
from history_db_recognition import insert_history

# Khởi tạo ứng dụng Flask
app = Flask(__name__)
# Khóa bí mật dùng cho session, bảo mật đăng nhập
app.secret_key = "abC!@#123_XYZ_long_random_string"

# Đăng ký các Blueprint vào ứng dụng Flask
app.register_blueprint(home_bp, url_prefix="/")            # Trang chủ
app.register_blueprint(dashboard_bp, url_prefix="/dashboard") # Dashboard quản trị
app.register_blueprint(login_bp, url_prefix="/login")          # Đăng nhập
app.register_blueprint(logout_bp, url_prefix="/logout")        # Đăng xuất
app.register_blueprint(register_bp, url_prefix="/register")    # Đăng ký tài khoản
app.register_blueprint(add_user_bp, url_prefix="/add_user")    # Thêm người dùng mới
app.register_blueprint(recognize_bp, url_prefix="/recognize")  # Nhận diện khuôn mặt
app.register_blueprint(webcam_bp, url_prefix="/webcam")        # Nhận diện qua webcam
app.register_blueprint(history_bp, url_prefix="/history")      # Lịch sử nhận diện

# Chạy ứng dụng Flask ở chế độ debug khi thực thi trực tiếp
if __name__ == "__main__":
    import webbrowser                   # Import module mở trình duyệt web
    url = "http://127.0.0.1:5000"       # Địa chỉ truy cập ứng dụng
    print(f"\nTruy cập ứng dụng tại: {url}\n") # In ra địa chỉ truy cập ứng dụng
    from waitress import serve
    serve(app, host="0.0.0.0", port=5000)
