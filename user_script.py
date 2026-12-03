import random
import time        
                   # 👽 👽 👽 👽 👽 👽 #
mega = 6          # # # 1 4 2 8 5 7 # # #
print('           THẦN TÀI VIETLOTT ĐẾN')
print('          BẮT ĐẦU QUAY SỐ MAY MẮN')
print('                 ✨Mega✨  ')

# Lấy ngẫu nhiên 6 số không trùng nhau từ 1 đến 45
so_mega = random.sample(range(1, 46), mega)

# Quay từng số ngẫu nhiên (chưa sắp xếp để tạo hồi hộp)
for so in so_mega:
  time.sleep(1)
  # :02d giúp định dạng số có 2 chữ số (ví dụ: 05 thay vì 5)
  print(f'                  🚥 {so:02d} 🚥 ')

# Sắp xếp bộ số từ nhỏ đến lớn và in kết quả trúng giải độc đắt
so_mega.sort()
day_so_chot = ' - '.join(f'{so:02d}' for so in so_mega)

time.sleep(1)    # # # 1 4 2 8 5 7 # # # 
print('         ~~~~~~~~~~~~~~~~~~~~~~~~~')
print(f'            BỘ SỐ MEGA MAY MẮN: ')
print(f'    ✨ {day_so_chot} ✨   ')
print('      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ ')
