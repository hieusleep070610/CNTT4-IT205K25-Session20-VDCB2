
# Lỗi IndexError do code là r = p[2] nhưng tuple(1) lại chỉ có 2 phần
# "N/A là chuỗi mà int() không thể chuyển ký tự sang số nguyên được"
# Code chưa sạch vì đặt tên biến theo kiểu viết tắt p,t,m,r
# Sửa
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Thiếu trường MMR
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: MMR không hợp lệ
]


def calculate_bonus(matches: int, mmr: int) -> float:
    """Tính tiền thưởng RP dựa trên số trận và điểm MMR."""
    return (matches * 10) + (int(mmr) * 0.5)


def process_rewards(player_records: list) -> None:
    """Duyệt danh sách tuyển thủ và in bảng tính thưởng RP."""
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:
        try:
            name    = record[0]
            matches = record[1]
            mmr     = record[2]  

            bonus = calculate_bonus(matches, mmr)  
            print(f"Tuyển thủ {name} nhận được {bonus} RP")

        except IndexError:
            name = record[0] if len(record) >= 1 else "Không rõ"
            print(f"[{name}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"[{name}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


# Chạy hệ thống
process_rewards(player_records)