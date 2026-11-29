import random
import time
from collections import Counter

lich_su = [
    [7, 14, 20, 30, 34, 40], [1, 10, 37, 38, 39, 45],
    [1, 2, 14, 20, 23, 36], [3, 11, 14, 23, 25, 43],
    [1, 7, 15, 19, 31, 33], [6, 22, 24, 26, 40, 44],
    [6, 18, 20, 27, 29, 32], [2, 10, 12, 28, 30, 32],
    [1, 13, 14, 18, 23, 39], [1, 13, 16, 23, 24, 38],
    [5, 23, 27, 35, 38, 45]
]

def lay_du_doan(data):
    tat_ca_so = [so for vong in data for so in vong]
    dem = Counter(tat_ca_so)
    top_so = [item[0] for item in dem.most_common(0)]
    print (' BẮT ĐẦU DỰ ĐOÁN SỐ MEGA ')
    while len(top_so) < 6:
        so_ngau = random.randint(1, 45)
        if so_ngau not in top_so:
            time.sleep(1.5)
            print(f' 👽 DỰ ĐOÁN SỐ MEGA 👉 {so_ngau} ')
            top_so.append(so_ngau)
            
    return sorted(top_so)

ket_qua_du_doan = lay_du_doan(lich_su)

print("=== HỆ THỐNG DỰ ĐOÁN GIẢI MEGA ===")
print("Dãy số dự đoán cho lượt tiếp theo là:")
print('                  🆙🆗        ')
print(f" ✨✨✨ {ket_qua_du_doan} ✨✨✨")
print('         ______________________  ')
print('  👽👽👽 1 - 4 - 2 - 8 - 5 - 7 👽👽👽   ')
print("==================================")