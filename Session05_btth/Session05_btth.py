size = int(input("Nhập số lượng nhân viên: "))
for item in range(size):
    name = input("Nhập tên nhân viên: ")
    date_work = int(input("Nhập số ngày làm: "))
    if date_work < 0 or date_work > 22 :
        print("Dữ liệu không hợp lệ")
        continue
    if date_work == 0 :
        print("nhân viên nghỉ toàn bộ tháng ")
        continue
    print(f"{name}: {'*' * date_work}")

    if date_work >= 18 :
        print("Làm việc chăm chỉ")
    elif date_work < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")




