
# Import các thư viện cần thiết
import os, pickle                # Thao tác file, lưu dữ liệu nhị phân
import numpy as np               # Xử lý mảng số
import face_recognition          # Thư viện nhận diện khuôn mặt
import cv2                       # Thư viện xử lý ảnh
import sys                       # Xử lý đối số dòng lệnh
from ultralytics import YOLO      # Thư viện YOLO (đã cài)


# Sử dụng: python update_single_embedding.py <person_name>
# Nếu không truyền tên, sẽ tự động quét tất cả người mới chưa có embeddings


# Đường dẫn tới thư mục dữ liệu và file output
dataset_dir = "dataset"          # Thư mục chứa ảnh từng người
out_file = "encodings.pkl"       # File lưu embeddings khuôn mặt


# Load dữ liệu embeddings cũ nếu có
if os.path.exists(out_file):
    with open(out_file, "rb") as f:
        data = pickle.load(f)
    old_names = set(data["names"])           # Tập tên đã có embeddings
    encodings = list(data["encodings"])      # Danh sách vector đặc trưng cũ
    names = list(data["names"])              # Danh sách tên cũ
else:
    old_names = set()
    encodings = []
    names = []


# Lấy tên người cần cập nhật embeddings
if len(sys.argv) > 1:
    persons = [sys.argv[1]]  # Nếu truyền tên thì chỉ cập nhật cho người đó
else:
    # Nếu không truyền tên, cập nhật cho tất cả người chưa có embeddings
    persons = [p for p in os.listdir(dataset_dir) if os.path.isdir(os.path.join(dataset_dir, p)) and p not in old_names]


# Duyệt qua từng người cần cập nhật
for person in persons:
    person_dir = os.path.join(dataset_dir, person)
    if not os.path.isdir(person_dir):
        continue  # Bỏ qua nếu không phải thư mục
    sys.stdout.buffer.write(f"[INFO] Đang cập nhật embeddings cho: {person}\n".encode("utf-8"))
    # Duyệt qua từng file ảnh của người đó
    for fname in os.listdir(person_dir):
        if not fname.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
            continue  # Bỏ qua file không phải ảnh
        path = os.path.join(person_dir, fname)
        try:
            img_bgr = cv2.imread(path)
            if img_bgr is None:
                sys.stdout.buffer.write(f"[SKIP] Không đọc được ảnh: {path}\n".encode("utf-8"))
                continue
            # Dùng YOLO để phát hiện khuôn mặt
            # Lưu ý: cần model YOLO đã được huấn luyện nhận diện khuôn mặt (ví dụ yolov8n-face.pt)
            model = YOLO('yolov8n-face.pt')  # Đổi tên model nếu bạn dùng model khác
            results = model(img_bgr)
            faces = []
            for r in results:
                for box in r.boxes:
                    cls = int(box.cls[0])
                    conf = float(box.conf[0])
                    if conf > 0.5:  # Ngưỡng confidence
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        faces.append((x1, y1, x2, y2))
            if len(faces) != 1:
                sys.stdout.buffer.write(f"[SKIP] Ảnh có {len(faces)} mặt: {path}\n".encode("utf-8"))
                continue
            x1, y1, x2, y2 = faces[0]
            face_img = img_bgr[y1:y2, x1:x2]
            if face_img.shape[0] < 60 or face_img.shape[1] < 60:
                sys.stdout.buffer.write(f"[SKIP] Mặt quá nhỏ: {path}\n".encode("utf-8"))
                continue
            # Chuyển sang RGB
            img = cv2.cvtColor(face_img, cv2.COLOR_BGR2RGB)
            img = np.ascontiguousarray(img, dtype=np.uint8)
            # Trích xuất vector đặc trưng khuôn mặt
            boxes = [(0, img.shape[1], img.shape[0], 0)]  # bounding box toàn bộ vùng mặt
            encoding = face_recognition.face_encodings(img, known_face_locations=boxes)[0]
            encodings.append(encoding)
            names.append(person)
            sys.stdout.buffer.write(f"[OK] {person} {fname}\n".encode("utf-8"))
        except Exception as e:
            sys.stdout.buffer.write(f"[ERR] {path} {e}\n".encode("utf-8"))


# Lưu danh sách embeddings và tên vào file nhị phân
with open(out_file, "wb") as f:
    pickle.dump({"encodings": encodings, "names": names}, f)


# In ra kết quả sau khi xử lý
sys.stdout.buffer.write(f"Saved {len(encodings)} embeddings -> {out_file}\n".encode("utf-8"))
