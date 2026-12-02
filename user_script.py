import random
import time

power = 6
print('             THẦN TÀI VIETLOTT ĐẾN')
print('            BẮT ĐẦU QUAY SỐ MAY MẮN')
print('                   POWER   ')
# Lấy ngẫu nhiên 6 số không trùng nhau từ 1 đến 45
so_power = random.sample(range(1, 56), power)

# Quay từng số ngẫu nhiên (chưa sắp xếp để tạo hồi hộp)
for so in so_power:
  time.sleep(1)
  # :02d giúp định dạng số có 2 chữ số (ví dụ: 05 thay vì 5)
  print(f'                  🚥 {so:02d} 🚥 ')

# Sắp xếp bộ số từ nhỏ đến lớn và in kết quả chốt
so_power.sort()
day_so_chot = ' - '.join(f'{so:02d}' for so in so_power)

time.sleep(1)
print('            ~~~~~~~~~~~~~~~~~~~~~~~~~')
print(f'                BỘ SỐ MAY MẮN: ')
print(f'       🚥 {day_so_chot} 🚥   ')
