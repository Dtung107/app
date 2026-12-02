import random

class DuDoanSo:
    def __init__(self, lich_su):
        self.lich_su = lich_su

    def tao_day_so_ngau_nhien(self):
        """
        Chọn ngẫu nhiên 6 số từ tập hợp các số đã từng xuất hiện 
        trong lịch sử chơi.
        """
        # 1. Gom tất cả các số từ lịch sử thành một danh sách phẳng
        tat_ca_so = [so for vong in self.lich_su for so in vong]
        
        # 2. Lọc các số duy nhất (sử dụng set để tránh trùng lặp)
        pool_so_da_choi = list(set(tat_ca_so))
        
        # 3. Chọn ngẫu nhiên 6 số từ tập hợp này
        # Nếu lịch sử có ít hơn 6 số, random.sample sẽ báo lỗi, 
        # nên ta dùng min() để đảm bảo an toàn
        so_luong = min(6, len(pool_so_da_choi))
        ket_qua = random.sample(pool_so_da_choi, so_luong)
        
        return sorted(ket_qua)

# Dữ liệu lịch sử
lich_su_choi = [
    [7, 14, 20, 30, 34, 40], [1, 10, 37, 38, 39, 45],
    [1, 2, 14, 20, 23, 36], [3, 11, 14, 23, 25, 43],
    [1, 7, 15, 19, 31, 33], [6, 22, 24, 26, 40, 44],
    [6, 18, 20, 27, 29, 32], [2, 10, 12, 28, 30, 32],
    [1, 13, 14, 18, 23, 39], [1, 13, 16, 23, 24, 38],
    [5, 23, 27, 35, 38, 45]
]

# Khởi tạo và chạy
he_thong = DuDoanSo(lich_su_choi)
du_doan = he_thong.tao_day_so_ngau_nhien()

print("=== 🖥️ HỆ THỐNG CHỌN SỐ (MEGA 2.0) 🖥️ ===")
print("_____________✨✨✨✨✨✨____________")
print(f"Bộ số ngẫu nhiên từ lịch sử: {du_doan}")
print("=======================================")