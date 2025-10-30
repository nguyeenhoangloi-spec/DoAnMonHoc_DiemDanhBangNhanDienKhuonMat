# Import các thư viện cần thiết
import os           # Thư viện thao tác với hệ thống file
import pickle       # Thư viện để đọc/ghi dữ liệu nhị phân (dạng đối tượng Python)


# Đường dẫn tới file embeddings và thư mục dataset
encodings_file = "encodings.pkl"   # File lưu dữ liệu khuôn mặt đã mã hóa
dataset_dir = "dataset"            # Thư mục chứa dữ liệu ảnh của từng người


# Đọc dữ liệu embeddings từ file encodings.pkl
with open(encodings_file, "rb") as f:
    data = pickle.load(f)           # Đọc dữ liệu nhị phân thành đối tượng Python
encodings = data["encodings"]      # Danh sách vector đặc trưng khuôn mặt
names = data["names"]              # Danh sách tên tương ứng với từng vector


# Lấy danh sách người còn tồn tại trong dataset (tên thư mục)
valid_names = set(os.listdir(dataset_dir))


# Lọc lại embeddings, chỉ giữ những người còn tồn tại trong dataset
new_encodings = []
new_names = []
for enc, name in zip(encodings, names):
    if name in valid_names:         # Nếu tên còn tồn tại trong dataset thì giữ lại
        new_encodings.append(enc)
        new_names.append(name)


# Ghi lại file encodings.pkl đã làm sạch (chỉ chứa người hợp lệ)
with open(encodings_file, "wb") as f:
    pickle.dump({"encodings": new_encodings, "names": new_names}, f)


# In ra kết quả sau khi làm sạch
print(f"Đã làm sạch encodings.pkl, còn lại {len(new_names)} người hợp lệ.")
