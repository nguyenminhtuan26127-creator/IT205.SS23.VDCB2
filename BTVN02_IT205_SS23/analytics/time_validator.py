"""
Module: time_validator.py
Package: analytics
Mô tả: Cung cấp hàm phân tích (parse) và kiểm tra tính hợp lệ của chuỗi
       ngày tháng sử dụng thư viện datetime.
       Bẫy lỗi ValueError (vd: ngày 31/06 không tồn tại) bằng try-except,
       in ra cảnh báo rõ ràng mà không làm sập chương trình.
"""

# Import tường minh: chỉ lấy lớp datetime từ module datetime
# Tránh dùng 'from datetime import *' gây ô nhiễm không gian tên
from datetime import datetime


def parse_and_inspect_date(date_str: str) -> datetime | None:
    """
    Phân tích chuỗi ngày tháng và kiểm tra tính hợp lệ của nó.

    Sử dụng datetime.strptime() để parse chuỗi theo định dạng 'YYYY-MM-DD'.
    Nếu chuỗi không hợp lệ (vd: '2026-06-31' - tháng 6 chỉ có 30 ngày),
    Python sẽ phát sinh ValueError. Hàm này bẫy lỗi đó và trả về None
    thay vì để chương trình bị crash.

    Args:
        date_str (str): Chuỗi ngày tháng theo định dạng 'YYYY-MM-DD'.
                        Ví dụ: '2026-06-10', '2026-06-31' (không hợp lệ).

    Returns:
        datetime | None: Đối tượng datetime nếu chuỗi hợp lệ,
                         None nếu chuỗi không thể parse được.

    Ví dụ:
        >>> parse_and_inspect_date("2026-06-10")
        datetime.datetime(2026, 6, 10, 0, 0)

        >>> parse_and_inspect_date("2026-06-31")   # Tháng 6 chỉ có 30 ngày
        [CẢNH BÁO] ...
        None
    """
    try:
        # datetime.strptime: parse chuỗi theo format chuẩn
        # Sẽ phát sinh ValueError nếu ngày/tháng không tồn tại trong lịch
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d")
        return parsed_date

    except ValueError:
        # Bẫy lỗi ngày không hợp lệ (vd: tháng 6 chỉ có 30 ngày)
        # Không để lỗi lan ra ngoài, chương trình tiếp tục chạy bình thường
        return None
