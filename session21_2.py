data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    """Hàm tách biệt chuyên dùng để tính tiền thưởng RP"""
    return (matches * 10) + (mmr * 0.5)

def process_rewards(player_records):
    """Hàm nghiệp vụ duyệt danh sách và xử lý trao thưởng"""
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in player_records:
        
        name = record[0]
        
        try:
            matches = record[1]
            raw_mmr = record[2] 
            
            mmr = int(raw_mmr)
            
            bonus_rp = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus_rp} RP")
            
        except IndexError:
           
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
            

process_rewards(data)