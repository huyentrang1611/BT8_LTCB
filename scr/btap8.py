# 1. Viết hàm tìm số lớn nhất trong ba số.
def tim_so_lon_nhat(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print("--- Bài 1: Tìm số lớn nhất ---")
so1, so2, so3 = 15, 8, 22
ket_qua = tim_so_lon_nhat(so1, so2, so3)
print(f"Số lớn nhất trong 3 số {so1}, {so2}, {so3} là: {ket_qua}")

# 2. Viết hàm tính tổng các số trong một danh sách (list).
def tinh_tong_danh_sach(danh_sach_so):
    tong = 0
    for so in danh_sach_so:
        tong += so
    return tong
print("--- Bài 2: Tính tổng danh sách ---")
danh_sach = [10, 20, 30, 40]
ket_qua = tinh_tong_danh_sach(danh_sach)
print(f"Tổng của danh sách {danh_sach} là: {ket_qua}")

# 3. Viết chương trình đảo ngược một chuỗi.
def dao_nguoc_chuoi(s):
    return s[::-1]

chuoi_ban_dau = "Nguyễn Lê Huyền Trang"
chuoi_dao_nguoc = dao_nguoc_chuoi(chuoi_ban_dau)

print(f'Chuỗi ban đầu: "{chuoi_ban_dau}"')
print(f'Chuỗi đảo ngược: "{chuoi_dao_nguoc}"')

# 4. Viết hàm tính giai thừa của một số (số nguyên không âm).
def tinh_giai_thua(n):
    if n < 0:
        return "Giai thừa không xác định cho số âm"
    elif n == 0:
        return 1
    else:
        return n * tinh_giai_thua(n - 1)
so_giai_thua = 10
ket_qua = tinh_giai_thua(so_giai_thua)
print(f"Giai thừa của {so_giai_thua} là: {ket_qua}")

# 5. Viết hàm kiểm tra một số có phải là số nguyên tố hay không.
def kiem_tra_so_nguyen_to(so):
    if so <= 1:
        return False
    for i in range(2, int(so**0.5) + 1):
        if so % i == 0:
            return False
    return True
so1 = 17
so2 = 18
print(f"Số {so1} có phải là số nguyên tố không? {kiem_tra_so_nguyen_to(so1)}")
print(f"Số {so2} có phải là số nguyên tố không? {kiem_tra_so_nguyen_to(so2)}")

# 6. Viết hàm để in ra:
# a. Tất cả các số nguyên tố nhỏ hơn một số N.
# b. N số nguyên tố đầu tiên.

def in_so_nguyen_to_nho_hon_N(n):
    print(f"\nCác số nguyên tố nhỏ hơn {n} là:")
    for so in range(2, n):
        if kiem_tra_so_nguyen_to(so):
            print(so, end=" ")
    print()


def in_N_so_nguyen_to_dau_tien(n):
    if n <= 0:
        print("Vui lòng nhập một số dương.")
        return

    count = 0
    so = 2
    print(f"\n{n} số nguyên tố đầu tiên là:")
    while count < n:
        if kiem_tra_so_nguyen_to(so):
            print(so, end=" ")
            count += 1
        so += 1
    print()
try:
    so_N = int(input("Nhập một số N để tìm các số nguyên tố nhỏ hơn nó: "))
    in_so_nguyen_to_nho_hon_N(so_N)

    so_luong = int(input("Nhập số lượng số nguyên tố đầu tiên muốn in: "))
    in_N_so_nguyen_to_dau_tien(so_luong)
except ValueError:
    print("Vui lòng nhập một số nguyên hợp lệ.")

# 7. Viết hàm kiểm tra một số có phải là số "Hoàn hảo" (Perfect) hay không.
# Sau đó in ra tất cả các số hoàn hảo nhỏ hơn 1000.
def kiem_tra_so_hoan_hao(n):

    if n <= 0:
        return False

    tong_uoc = 0
    for i in range(1, n):
        if n % i == 0:
            tong_uoc += i

    return tong_uoc == n


def tim_so_hoan_hao_nho_hon_1000():

    print("Các số hoàn hảo nhỏ hơn 1000 là:")
    for so in range(1, 1000):
        if kiem_tra_so_hoan_hao(so):
            print(so, end=" ")
    print()

tim_so_hoan_hao_nho_hon_1000()

import string
# 8. Viết hàm kiểm tra một chuỗi có phải là pangram hay không.
def kiem_tra_pangram(s):
    bang_chu_cai = set(string.ascii_lowercase)
    chuoi_set = set(s.lower())
    return bang_chu_cai.issubset(chuoi_set)

cau_pangram = "The quick brown fox jumps over the lazy dog"
cau_thuong = "Xin chao the gioi"

print(f'Câu "{cau_pangram}" có phải là pangram không? {kiem_tra_pangram(cau_pangram)}')
print(f'Câu "{cau_thuong}" có phải là pangram không? {kiem_tra_pangram(cau_thuong)}')