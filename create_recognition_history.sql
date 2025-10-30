CREATE TABLE users ( -- Tạo bảng lưu thông tin người dùng
    id SERIAL PRIMARY KEY, -- Khóa chính, tự động tăng
    fullname VARCHAR(100) NOT NULL, -- Họ tên, bắt buộc nhập
    email VARCHAR(100) NOT NULL UNIQUE, -- Email, bắt buộc, không trùng lặp
    phone VARCHAR(20) NOT NULL, -- Số điện thoại, bắt buộc nhập
    username VARCHAR(50) NOT NULL UNIQUE, -- Tên đăng nhập, bắt buộc, không trùng lặp
    password VARCHAR(255) NOT NULL -- Mật khẩu, bắt buộc nhập
);

INSERT INTO users (fullname, email, phone, username, password)
VALUES ('Admin', 'admin@example.com', '0123456789', 'admin', 'admin123'); -- Thêm tài khoản admin mẫu
INSERT INTO users (fullname, email, phone, username, password)
VALUES ('Nguyen Van A', 'user@example.com', '0987654321', 'user1', 'user123'); -- Thêm tài khoản người dùng mẫu

CREATE TABLE IF NOT EXISTS recognition_history ( -- Tạo bảng lưu lịch sử nhận diện
    id SERIAL PRIMARY KEY, -- Khóa chính, tự động tăng
    label VARCHAR(200), -- Nhãn nhận diện (ví dụ: tên người)
    fullname VARCHAR(200), -- Họ tên đầy đủ
    source VARCHAR(50), -- Nguồn nhận diện: 'upload' hoặc 'webcam'
    confidence REAL, -- Độ tin cậy của nhận diện
    captured_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- Thời gian nhận diện, mặc định là thời điểm hiện tại
    extra JSONB -- Trường lưu thông tin bổ sung dưới dạng JSON
);