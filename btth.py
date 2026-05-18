import random

name = input("Nhập tên bệnh nhân: ")
sex = input("Nhập giới tính: ")
year = int(input("Nhập năm sinh: "))
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
sick = input("Nhập triệu chứng ban đầu: ")
price = float(input("Nhập chi phí: "))

random_id = random.randint(100, 999)

id = f"BN{year}{random_id}"
print("--- Thẻ bệnh nhân ---")

print(f"Mã bệnh nhân: {id}", type(id)) 
print(f"Tên bệnh nhân: {name}", type(name))
print(f"Giới tính: {sex}", type(sex))
print(f"Năm sinh: {year}", type(year))
print(f"Số điện thoại: {phone}", type(phone))
print(f"Email: {email}", type(email))
print(f"Triệu chứng ban đầu: {sick}", type(sick))
print(f"Chi phí: {price}", type(price))
