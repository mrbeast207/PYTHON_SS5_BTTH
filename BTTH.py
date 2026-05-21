nv = int(input('Nhập số lượng nhân viên: '))
for i in range(nv):
    print()
    name = input('Nhập tên nhân viên: ')
    days = int(input('Nhập số ngày làm: '))
    if days < 0 or days > 22:
        print("Dữ liệu không hợp lệ")
        continue
    if days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
    else:
        print(f"{name}: ", end="")
        for j in range(days):
            print("*", end="")
        print()
        
        if days >= 20:
            print("Làm việc chăm chỉ")
        else:
            print("Làm việc ít")