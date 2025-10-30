
# Import các thư viện cần thiết
from flask import Blueprint, render_template, request, redirect, session, url_for  # Flask web framework
from connect_postgres import get_connection  # Hàm kết nối tới cơ sở dữ liệu Postgres


# Tạo Blueprint cho module đăng nhập
login_bp = Blueprint("login", __name__)


# Route xử lý đăng nhập
@login_bp.route("/", methods=["GET", "POST"])
def index():
    # Nếu đã đăng nhập thì chuyển hướng sang dashboard
    if "username" in session:
        return redirect("/dashboard")

    error_message = ""  # Biến lưu thông báo lỗi
    username = ""       # Biến lưu tên đăng nhập
    if request.method == "POST":  # Nếu người dùng gửi form đăng nhập
        username = request.form.get("username")   # Lấy username từ form
        password = request.form.get("password")   # Lấy password từ form
        try:
            conn = get_connection()                # Kết nối tới database
            cur = conn.cursor()                    # Tạo cursor để truy vấn
            cur.execute(
                "SELECT id FROM users WHERE username=%s AND password=%s",
                (username, password)
            )                                     # Truy vấn kiểm tra tài khoản
            result = cur.fetchone()                # Lấy kết quả truy vấn
            cur.close()                            # Đóng cursor
            conn.close()                           # Đóng kết nối DB
            if result:
                session["username"] = username    # Lưu username vào session
                return redirect("/dashboard")     # Đăng nhập thành công, chuyển hướng
            else:
                error_message = "Sai tài khoản hoặc mật khẩu."  # Sai thông tin đăng nhập
        except Exception:
            error_message = "Lỗi kết nối cơ sở dữ liệu."        # Lỗi kết nối DB

    # Render template tách riêng HTML + CSS
    return render_template("login.html", error_message=error_message, username=username)  # Hiển thị trang đăng nhập
