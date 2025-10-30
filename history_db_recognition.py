# Import class Json để chuyển dict Python thành kiểu JSON khi lưu vào PostgreSQL (cột kiểu json/jsonb)
from psycopg2.extras import Json
from connect_postgres import get_connection

def insert_history(label, fullname, source="upload", confidence=None, extra=None):
    """Chèn một bản ghi vào bảng lịch sử nhận diện.

    extra: dict sẽ được lưu dưới dạng JSONB
    Trả về (id, captured_at) nếu thành công, hoặc None nếu lỗi.
    """
    sql = """
    INSERT INTO recognition_history (label, fullname, source, confidence, extra)
    VALUES (%s, %s, %s, %s, %s)
    RETURNING id, captured_at;
    """
    conn = None
    try:
        conn = get_connection()
        cur = conn.cursor()
        payload = Json(extra) if extra is not None else None
        cur.execute(sql, (label, fullname, source, confidence, payload))
        row = cur.fetchone()
        conn.commit()
        cur.close()
        return row
    except Exception as e:
        print(f"[DB] insert_history error: {e}")
        return None
    finally:
        if conn:
            conn.close()


def fetch_history(limit=100):
    """Lấy lịch sử gần nhất, trả về list các dict."""
    sql = """
    SELECT id, label, fullname, source, confidence, captured_at, extra
    FROM recognition_history
    ORDER BY captured_at DESC
    LIMIT %s;
    """
    conn = None
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(sql, (limit,))
        rows = cur.fetchall()
        cur.close()
        results = []
        for r in rows:
            results.append({
                "id": r[0],
                "label": r[1],
                "fullname": r[2],
                "source": r[3],
                "confidence": r[4],
                "captured_at": r[5],
                "extra": r[6]
            })
        return results
    except Exception as e:
        print(f"[DB] fetch_history error: {e}")
        return []
    finally:
        if conn:
            conn.close()


def fetch_all_history():
    """Lấy toàn bộ lịch sử, trả về list các dict."""
    sql = """
    SELECT id, label, fullname, source, confidence, captured_at, extra
    FROM recognition_history
    ORDER BY captured_at DESC;
    """
    conn = None
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        cur.close()
        results = []
        for r in rows:
            results.append({
                "id": r[0],
                "label": r[1],
                "fullname": r[2],
                "source": r[3],
                "confidence": r[4],
                "captured_at": r[5],
                "extra": r[6]
            })
        return results
    except Exception as e:
        print(f"[DB] fetch_all_history error: {e}")
        return []
    finally:
        if conn:
            conn.close()
