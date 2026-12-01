import random
import time
from collections import Counter

lich_su = [
    [10, 22, 31, 39, 43, 54], [6, 20, 34, 41, 49, 52],
    [5, 19, 20, 26, 44, 53], [1, 2, 21, 38, 39, 51],
    [17, 25, 33, 34, 35, 36], [5, 28, 36, 42, 45, 47],
    [6, 20, 36, 41, 49, 52], [3, 13, 21, 23, 38, 43],
    [7, 29, 44, 45, 50, 54], [36, 40, 43, 46, 50, 55],
    [14, 18, 24, 28, 34, 55], [4, 27, 37, 39, 42, 49]
]

def lay_du_doan(data):
    tat_ca_so = [so for vong in data for so in vong]
    dem = Counter(tat_ca_so)
    top_so = [item[0] for item in dem.most_common(0)]
    print (' BẮT ĐẦU DỰ ĐOÁN SỐ POWER ')
    while len(top_so) < 6:
        so_power = random.randint(1, 55)
        if so_power not in top_so:
            time.sleep(1.5)
            print(f' 👽 DỰ ĐOÁN SỐ POWER 👉 {so_power} ')
            top_so.append(so_power)
            
    return sorted(top_so)

ket_qua_du_doan = lay_du_doan(lich_su)

print("=== HỆ THỐNG DỰ ĐOÁN GIẢI POWER ===")
print("Dãy số dự đoán cho lượt tiếp theo là:")
print('                  🆙🆗        ')
print(f" ✨✨✨ {ket_qua_du_doan} ✨✨✨")
print('         ______________________  ')
print('  👽👽👽 1 - 4 - 2 - 8 - 5 - 7 👽👽👽   ')
print("==================================")