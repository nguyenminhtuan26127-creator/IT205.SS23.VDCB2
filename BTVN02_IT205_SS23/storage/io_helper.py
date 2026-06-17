"""
Module: io_helper.py
Package: storage
Mô tả: Cung cấp hàm khởi tạo thư mục lưu trữ một cách an toàn,
       sử dụng os.makedirs() với tham số exist_ok=True để tránh
       lỗi FileExistsError khi thư mục đã tồn tại.
"""

import os  # Import tường minh module os


def safe_create_dir(path: str) -> bool:
    """
    Tạo thư mục tại đường dẫn được chỉ định một cách an toàn.

    Khác với os.mkdir() (chỉ tạo một cấp, sập nếu đã tồn tại),
    hàm này dùng os.makedirs() với exist_ok=True để:
      - Tạo tất cả các thư mục cha còn thiếu trong đường dẫn lồng nhau.
      - Không phát sinh lỗi nếu thư mục đã tồn tại.

    Args:
        path (str): Đường dẫn thư mục cần tạo
                    (có thể là đường dẫn lồng nhau, vd: 'media_vault/2026/video').

    Returns:
        bool: True nếu thư mục được tạo thành công hoặc đã tồn tại,
              False nếu có lỗi không mong muốn xảy ra.

    Ví dụ:
        >>> safe_create_dir("media_vault/2026/video")  # Tạo cả cây thư mục
        True
        >>> safe_create_dir("media_vault/2026/video")  # Gọi lần 2 -> không lỗi
        True
    """
    try:
        # exist_ok=True: bỏ qua lỗi FileExistsError nếu thư mục đã tồn tại
        # parents=True tương đương: tự tạo thư mục cha nếu chưa có
        os.makedirs(path, exist_ok=True)
        return True
    except OSError as os_error:
        # Bẫy các lỗi hệ thống khác (vd: không có quyền ghi, đĩa đầy...)
        print(f"  [OS ERROR] Không thể tạo thư mục '{path}': {os_error}")
        return False
