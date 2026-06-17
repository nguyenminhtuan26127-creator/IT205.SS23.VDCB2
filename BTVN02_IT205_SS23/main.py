"""
File: main.py (Dieu phoi trung tam - Orchestrator)
Du an: Rikkei Media - He thong Quan ly Luu tru Tu dong

Mo ta:
    Day la diem khoi dong chinh (entry point) cua he thong.
    Tep nay chi chiu trach nhiem dieu phoi: doc du lieu, goi dung ham
    tu dung module, va in bao cao ket qua ra console.

Import tuong minh (Explicit Import):
    - Chi import nhung gi thuc su can dung, khong dung wildcard (*).
    - Giup tranh xung dot ten bien (name collision) va de doc hon.
"""

# ============================================================
# IMPORT TUONG MINH - Explicit, clean imports
# ============================================================
# Package storage: quan ly dia va thu muc
from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir

# Package analytics: kiem tra va phan tich du lieu thoi gian
from analytics.time_validator import parse_and_inspect_date


# ============================================================
# DU LIEU THO - Danh sach tep tin tu phong hau ky
# Ten bien ro rang theo chuan snake_case tieng Anh
# ============================================================
raw_media_file_list = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },  # Hop le - audio
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },  # Sai ngay (Thang 6 chi co 30 ngay -> ValueError)
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    },  # Hop le - video
]

# ============================================================
# CAU HINH - Hang so he thong
# ============================================================
BASE_STORAGE_DIR = "media_vault"  # Thu muc goc luu tru
BLOCK_SIZE_BYTES = 4096           # Kich thuoc khoi phan vung: 4KB


def classify_media_type(filename: str) -> str:
    """
    Phan loai tep tin dua tren phan mo rong (extension).

    Args:
        filename (str): Ten tep tin, vi du: 'clip.mp4', 'podcast.mp3'.

    Returns:
        str: 'video' neu la tep video (.mp4, .mkv, .avi),
             'audio' neu la tep audio (.mp3, .wav, .aac),
             'unknown' neu khong xac dinh duoc.
    """
    video_extensions = {".mp4", ".mkv", ".avi", ".mov", ".wmv"}
    audio_extensions = {".mp3", ".wav", ".aac", ".flac", ".ogg"}

    # Lay phan mo rong: 'clip_short.mp4' -> '.mp4'
    file_extension = "." + filename.rsplit(".", 1)[-1].lower()

    if file_extension in video_extensions:
        return "video"
    elif file_extension in audio_extensions:
        return "audio"
    else:
        return "unknown"


def process_media_files(file_list: list) -> None:
    """
    Ham chinh dieu phoi toan bo qua trinh xu ly danh sach tep tin.

    Args:
        file_list (list): Danh sach dict chua thong tin ky thuat cua tep tin.
    """
    # --- Khoi tao ha tang luu tru ---
    print("======== HE THONG QUAN LY LUU TRU RIKKEI MEDIA ======")
    print("[SYSTEM] Kiem tra ha tang luu tru... ", end="")

    # Tao thu muc goc va cac thu muc con mot cach an toan
    safe_create_dir(f"{BASE_STORAGE_DIR}/video")
    safe_create_dir(f"{BASE_STORAGE_DIR}/audio")

    print("Hoan Tat.")
    print("-" * 75)

    # --- Thong ke ---
    total_file_count = len(file_list)
    success_count = 0
    failed_count = 0

    # --- Vong lap xu ly chinh ---
    for media_file_info in file_list:
        filename        = media_file_info["filename"]
        size_bytes      = media_file_info["size_bytes"]
        upload_date_str = media_file_info["upload_at"]

        print(f"\n[TEP TIN: {filename}]")

        # BUOC 1: Kiem tra tinh hop le cua ngay upload
        # parse_and_inspect_date tra ve None neu ngay khong hop le
        parsed_upload_date = parse_and_inspect_date(upload_date_str)

        if parsed_upload_date is None:
            # Ngay khong hop le -> danh dau that bai, bo qua tep nay
            print(
                f" + Trang thai phan loai: [THAT BAI] "
                f"(Loi: Dinh dang ngay upload '{upload_date_str}' khong ton tai)"
            )
            failed_count += 1
            continue  # Chuyen sang tep tin tiep theo

        # BUOC 2: Tinh so block dia chiem dung
        number_of_blocks = calculate_disk_blocks(size_bytes, BLOCK_SIZE_BYTES)

        # BUOC 3: Phan loai loai tep tin (video / audio)
        media_type = classify_media_type(filename)

        # BUOC 4: Tao thu muc luu tru theo loai va nam upload
        upload_year  = parsed_upload_date.strftime("%Y")
        storage_path = f"{BASE_STORAGE_DIR}/{upload_year}/{media_type}"
        safe_create_dir(storage_path)

        # BUOC 5: In bao cao thanh cong
        print(f" + Dung luong thuc te: {size_bytes:,} Bytes")
        print(f" + So khoi phan vung (4KB Block): {number_of_blocks} Blocks")
        print(
            f" + Trang thai phan loai: [HOP LE] "
            f"(Luu tru vao thu muc '{media_type}')"
        )
        success_count += 1

    # --- In tong ket ---
    print("\n" + "=" * 54)
    print(
        f"TIEN DO QUET: Hoan thanh xu ly {success_count}/{total_file_count} "
        f"tep tin thanh cong. He thong on dinh."
    )


# ============================================================
# DIEM KHOI DONG - Entry Point
# ============================================================
if __name__ == "__main__":
    process_media_files(raw_media_file_list)
