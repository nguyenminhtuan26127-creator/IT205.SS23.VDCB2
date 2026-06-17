"""
Module: disk_manager.py
Package: storage
Mô tả: Cung cấp hàm tính toán số khối phân vùng ổ đĩa (disk blocks)
       mà một tệp tin chiếm dụng, sử dụng hàm làm tròn lên chuẩn của
       thư viện math để đảm bảo tính chính xác.
"""

import math  # Import tường minh, chỉ lấy module math


def calculate_disk_blocks(size_bytes: int, block_size: int = 4096) -> int:
    """
    Tính số khối phân vùng ổ đĩa (disk blocks) mà một tệp tin chiếm dụng.

    Sử dụng math.ceil để làm tròn lên, đảm bảo dù tệp tin nhỏ hơn một
    block thì vẫn chiếm tối thiểu 1 block trên ổ đĩa.

    Args:
        size_bytes (int): Dung lượng thực tế của tệp tin tính bằng Bytes.
        block_size  (int): Kích thước mỗi khối phân vùng (mặc định: 4096 Bytes = 4KB).

    Returns:
        int: Số lượng block mà tệp tin chiếm dụng trên ổ đĩa.

    Ví dụ:
        >>> calculate_disk_blocks(4500)   # 4500 / 4096 = 1.098 -> ceil -> 2
        2
        >>> calculate_disk_blocks(8200)   # 8200 / 4096 = 2.002 -> ceil -> 3
        3
        >>> calculate_disk_blocks(4096)   # 4096 / 4096 = 1.0   -> ceil -> 1
        1
    """
    if size_bytes <= 0:
        return 0

    # math.ceil: luôn làm tròn lên -> tránh trường hợp tệp tin chiếm 0 block
    number_of_blocks = math.ceil(size_bytes / block_size)
    return number_of_blocks
