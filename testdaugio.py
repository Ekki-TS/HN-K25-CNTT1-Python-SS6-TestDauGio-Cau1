# Câu 1
price = int(input("Đơn giá của sản phẩm: "))
quantity = int(input("Số lượng mua: "))

total = price * quantity 

if total >= 1000000:
    total = total * 0.9 
elif total < 1000000:
    total = total

print(f"Số tiền bạn phải thanh toán là: {total}")


# Câu 2
password = 123456
attempt = 1

for i in range (1, 4):
    attempt += 1
    type_password = int(input("Vui lòng nhập mật khẩu: "))

    if attempt <= 3:
        if type_password != password:
            print("Mật khẩu sai, vui lòng nhập lại!")
            continue
        elif type_password == password:
            print("Đăng nhập thành công!")
            break
    print("Tài khoản đã bị khóa!")

# Câu 3 

quantity = int(input("Nhập số thùng hàng hợp lệ: "))
total_product = 0
product = 0
count = 0

for i in range (1, quantity + 1):
    product = int(input(f"Nhập số lượng sản phẩm thùng {i}: "))

    if product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif product == 0:
        break
    else:
        total_product += product
        count += 1

print(f"Tổng số thùng hàng hợp lệ đã đếm:{count}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}")
