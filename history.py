from flask import Blueprint, render_template, request
from history_db_recognition import fetch_history
from history_db_recognition import fetch_all_history
from flask import Response
import io
from openpyxl import Workbook
import json

history_bp = Blueprint("history", __name__)


@history_bp.route("/")
def index():
    # optional ?limit= parameter
    try:
        limit = int(request.args.get("limit", 50))
    except Exception:
        limit = 50
    rows = fetch_history(limit=limit)
    return render_template("history.html", rows=rows)


@history_bp.route("/export_excel")
def export_excel():
    """Export lịch sử điểm danh đã lọc dưới dạng Excel"""
    # Lấy tham số filter từ request
    q = request.args.get("q", "").strip().lower()
    source_filter = request.args.get("source", "")

    # Lấy toàn bộ dữ liệu
    all_rows = fetch_all_history()

    # Áp dụng filter
    filtered_rows = []
    for r in all_rows:
        label = (r.get("label") or "").lower()
        fullname = (r.get("fullname") or "").lower()
        source = r.get("source") or ""

        # Filter theo search query
        match_q = q == "" or q in label or q in fullname

        # Filter theo source
        match_source = source_filter == "" or source == source_filter

        if match_q and match_source:
            filtered_rows.append(r)

    # Khi export, không giới hạn số lượng (xuất tất cả kết quả đã filter)
    # Chỉ giới hạn khi hiển thị trên trang web

    # Tạo workbook Excel
    wb = Workbook()
    ws = wb.active
    ws.title = "Lịch sử nhận diện"  # type: ignore

    # Header
    headers = ["ID", "Thời gian", "Nhãn", "Họ tên", "Nguồn", "Độ tin cậy", "Thông tin thêm"]
    for col_num, header in enumerate(headers, 1):
        ws.cell(row=1, column=col_num, value=header)  # type: ignore

    # Data
    for row_num, r in enumerate(filtered_rows, 2):
        ws.cell(row=row_num, column=1, value=r.get("id", ""))  # type: ignore
        ws.cell(row=row_num, column=2, value=str(r.get("captured_at", "")))  # type: ignore
        ws.cell(row=row_num, column=3, value=r.get("label", ""))  # type: ignore
        ws.cell(row=row_num, column=4, value=r.get("fullname", ""))  # type: ignore
        ws.cell(row=row_num, column=5, value=r.get("source", ""))  # type: ignore
        ws.cell(row=row_num, column=6, value=r.get("confidence", ""))  # type: ignore
        
        # Format cột Extra đẹp hơn
        extra = r.get("extra", "")
        extra_text = ""
        if isinstance(extra, dict):
            if "track_id" in extra:
                extra_text = f"Track: {extra['track_id']}"
            elif "file" in extra:
                extra_text = f"File: {extra['file']}"
        elif extra:
            extra_text = str(extra)
        ws.cell(row=row_num, column=7, value=extra_text)  # type: ignore

    # Tự động điều chỉnh độ rộng cột
    for column in ws.columns:  # type: ignore
        max_length = 0
        column_letter = column[0].column_letter  # type: ignore
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)  # Giới hạn max width
        ws.column_dimensions[column_letter].width = adjusted_width  # type: ignore

    # Lưu vào memory buffer
    buffer = io.BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    return Response(
        buffer.getvalue(),
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        headers={"Content-Disposition": "attachment;filename=lich_su_nhan_dien.xlsx"}
    )


@history_bp.route("/export_webcam_attendance", methods=["POST"])
def export_webcam_attendance():
    """Export danh sách điểm danh webcam dưới dạng Excel"""
    try:
        # Lấy danh sách labels từ form
        labels_json = request.form.get("labels", "[]")
        labels = json.loads(labels_json)
        
        if not labels:
            return "No attendance data", 400
        
        # Lấy toàn bộ dữ liệu từ database
        all_rows = fetch_all_history()
        
        # Lọc chỉ những bản ghi có label trong danh sách điểm danh
        # Và chỉ lấy bản ghi mới nhất của mỗi label
        label_latest_record = {}
        for r in all_rows:
            label = r.get("label")
            if label in labels:
                captured_at = r.get("captured_at")
                # Nếu chưa có record cho label này, hoặc record này mới hơn
                if label not in label_latest_record:
                    label_latest_record[label] = r
                elif captured_at and label_latest_record[label].get("captured_at"):
                    if captured_at > label_latest_record[label].get("captured_at"):
                        label_latest_record[label] = r
        
        # Chuyển dict thành list và sắp xếp theo thứ tự trong labels
        filtered_rows = []
        for label in labels:
            if label in label_latest_record:
                filtered_rows.append(label_latest_record[label])
        
        # Tạo workbook Excel
        wb = Workbook()
        ws = wb.active
        ws.title = "Điểm danh Webcam"  # type: ignore
        
        # Header
        headers = ["STT", "Thời gian", "Nhãn", "Họ tên", "Độ tin cậy"]
        for col_num, header in enumerate(headers, 1):
            ws.cell(row=1, column=col_num, value=header)  # type: ignore
        
        # Data
        for row_num, r in enumerate(filtered_rows, 2):
            ws.cell(row=row_num, column=1, value=row_num - 1)  # STT  # type: ignore
            ws.cell(row=row_num, column=2, value=str(r.get("captured_at", "")))  # type: ignore
            ws.cell(row=row_num, column=3, value=r.get("label", ""))  # type: ignore
            ws.cell(row=row_num, column=4, value=r.get("fullname", ""))  # type: ignore
            ws.cell(row=row_num, column=5, value=r.get("confidence", ""))  # type: ignore
        
        # Tự động điều chỉnh độ rộng cột
        for column in ws.columns:  # type: ignore
            max_length = 0
            column_letter = column[0].column_letter  # type: ignore
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width  # type: ignore
        
        # Lưu vào memory buffer
        buffer = io.BytesIO()
        wb.save(buffer)
        buffer.seek(0)
        
        return Response(
            buffer.getvalue(),
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            headers={"Content-Disposition": "attachment;filename=diem_danh_webcam.xlsx"}
        )
    except Exception as e:
        print(f"Error exporting webcam attendance: {e}")
        return f"Error: {str(e)}", 500
