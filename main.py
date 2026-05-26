# PHÂN TÍCH LỖI

# Quy tắc y khoa:
# - heart_rate > 120  -> RED
# - heart_rate > 100  -> YELLOW
# - heart_rate < 60   -> BLUE
# - 60 đến 100        -> GREEN

# CODE CŨ BỊ LỖI

heart_rate = 135

if heart_rate > 100:
    level = "YELLOW"

elif heart_rate > 120:
    level = "RED"

elif heart_rate < 60:
    level = "BLUE"

else:
    level = "GREEN"

print("Mức độ:", level)

# TRACE CODE

# heart_rate = 135

# Kiểm tra:
# 135 > 100 -> True

# level = "YELLOW"

# Vì if-elif-else chạy từ trên xuống dưới,
# khi gặp điều kiện đúng đầu tiên,
# chương trình sẽ bỏ qua các điều kiện phía dưới.

# Do đó:
# elif heart_rate > 120
# không được kiểm tra nữa.

# Kết quả:
# bệnh nhân 135 nhịp/phút
# bị phân loại sai thành YELLOW.


# CODE ĐÃ SỬA ĐÚNG

print("\nHỆ THỐNG PHÂN LOẠI NHỊP TIM")

heart_rate = int(input("Nhập nhịp tim bệnh nhân: "))

# Kiểm tra mức nguy hiểm cao nhất trước

if heart_rate > 120:
    level = "RED - Nguy kịch, cấp cứu ngay"

elif heart_rate > 100:
    level = "YELLOW - Bất thường, cần theo dõi sát"

elif heart_rate < 60:
    level = "BLUE - Nhịp tim chậm, cần kiểm tra thêm"

else:
    level = "GREEN - Ổn định, chờ theo thứ tự"

print("Kết quả phân loại:", level)