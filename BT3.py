# Phân Tích Và Thiết Kế Giải Pháp
# (1) Phân Tích Input/Output
# Chức năng 1: Hiển thị danh sách đơn hàng
# Input

# Output

# Chọn số 1

# In danh sách theo thứ tự với số thứ tự hoặc thông báo danh sách trống

# Chức năng 2: Thêm đơn hàng mới
# Input

# Output

# Mã đơn hàng (string)

# Danh sách sau khi thêm (đã chuẩn hóa: strip + upper)

# Chức năng 3: Xóa đơn hàng theo mã
# Input

# Output

# Mã đơn hàng cần xóa

# Danh sách sau khi xóa hoặc thông báo lỗi

# Chức năng 4: Thoát
# Input

# Output

# Chọn số 4

# Thông báo thoát và dừng chương trình

# (2) Đề Xuất Giải Pháp
# Các phương thức và hàm cần sử dụng:
# Phương thức/Hàm

# Mô tả

# strip()

# Loại bỏ khoảng trắng đầu/cuối

# upper()

# Chuyển thành chữ hoa

# append()

# Thêm phần tử vào cuối list

# remove()

# Xóa phần tử theo giá trị

# in

# Kiểm tra tồn tại trong list

# len()

# Đếm số phần tử

# Kiểm tra dữ liệu hợp lệ:
# Edge case 1: Chuẩn hóa input bằng strip() + upper()
# Edge case 2: Kiểm tra if order_code not in order_list
# Edge case 3: Kiểm tra isdigit() và 1 <= choice <= 4
# (3) Thiết Kế Thuật Toán

# Copy code
# 1. KHOI TAO danh sach don hang
#    order_list = ["GE001", "GE002", "GE003"]

# 2. LAP VO HAN:
#    a. HIEN THI menu
#    b. NHAP lua chon
#    c. NEU lua chon khong hop le:
#         - In thong bao loi
#         - QUAY LAI buoc a
      
#    d. THEO lua chon:
#       - Case 1: HIEN THI danh sach
#         * NEU list rong: In "Danh sach trong"
#         * NEU co phan tu: In theo thu tu 1, 2, 3...
        
#       - Case 2: THEM don hang
#         * NHAP ma don hang
#         * CHUAN HOA: strip() + upper()
#         * THEM vao cuoi: append()
#         * IN danh sach sau khi them
        
#       - Case 3: XOA don hang
#         * NHAP ma don hang can xoa
#         * CHUAN HOA: strip() + upper()
#         * NEU ton tai: XOA bang remove()
#         * NEU khong ton tai: In thong bao loi
        
#       - Case 4: THOAT
#         * In thong bao thoat
#         * DUNG vong lap
# (4) Triển Khai Code
# python

# Copy code
# # Khoi tao danh sach don hang ban dau
# order_list = ["GE001", "GE002", "GE003"]

# # Vong lap chinh
# while True:
#     # Hien thi menu
#     print("\n===== HE THONG QUAN LY DON HANG GRAB EXPRESS =====")
#     print("1. Hien thi danh sach don hang")
#     print("2. Them don hang moi")
#     print("3. Xoa don hang theo ma")
#     print("4. Thoat chuong trinh")
    
#     # Nhap lua chon
#     choice = input("Chon chuc nang: ")
    
#     # Xu ly edge case 3: nhap lua chon khong hop le
#     if not choice.isdigit():
#         print("Lua chon khong hop le, vui long nhap lai!")
#         continue
    
#     choice = int(choice)
#     if choice < 1 or choice > 4:
#         print("Lua chon khong hop le, vui long nhap lai!")
#         continue
    
#     # Xu ly tung chuc nang
#     # ==================== CHUC NANG 1 ====================
#     if choice == 1:
#         print("\n--- Chuc nang 1: Hien thi danh sach don hang ---")
        
#         # Kiem tra danh sach co rong khong
#         if len(order_list) == 0:
#             print("Danh sach don hang hien dang trong.")
#         else:
#             print("Danh sach don hang hien tai:")
#             for index, order in enumerate(order_list, start=1):
#                 print(f"  {index}. {order}")
    
#     # ==================== CHUC NANG 2 ====================
#     elif choice == 2:
#         print("\n--- Chuc nang 2: Them don hang moi ---")
        
#         # Nhap ma don hang
#         new_order = input("Nhap ma don hang moi: ")
        
#         # Xu ly edge case 1: chuan hoa khoang trang va chuyen hoa
#         new_order = new_order.strip().upper()
        
#         if new_order == "":
#             print("Ma don hang khong duoc de trong!")
#         else:
#             # Them don hang vao cuoi danh sach
#             order_list.append(new_order)
#             print(f"Da them don hang: {new_order}")
#             print(f"Danh sach sau khi them: {order_list}")
    
#     # ==================== CHUC NANG 3 ====================
#     elif choice == 3:
#         print("\n--- Chuc nang 3: Xoa don hang theo ma ---")
        
#         # Nhap ma don hang can xoa
#         delete_order = input("Nhap ma don hang can xoa: ")
        
#         # Xu ly edge case 1: chuan hoa khoang trang va chuyen hoa
#         delete_order = delete_order.strip().upper()
        
#         # Kiem tra xem ma don hang co ton tai khong
#         if delete_order == "":
#             print("Ma don hang khong duoc de trong!")
#         elif delete_order not in order_list:
#             # Xu ly edge case 2: khong tim thay ma don hang
#             print(f"Khong tim thay ma don hang {delete_order} can xoa!")
#         else:
#             # Xoa don hang khoi danh sach
#             order_list.remove(delete_order)
#             print(f"Da xoa don hang: {delete_order}")
#             print(f"Danh sach sau khi xoa: {order_list}")
    
#     # ==================== CHUC NANG 4 ====================
#     elif choice == 4:
#         print("\n--- Thoat chuong trinh ---")
#         print("Cam on ban da su dung he thong Grab Express!")
#         print("Tam biet va hen gap lai!")
#         break
# Kết Quả Minh Họa
# Trường hợp 1: Hiển thị danh sách

# Copy code
# ===== HE THONG QUAN LY DON HANG GRAB EXPRESS =====
# 1. Hien thi danh sach don hang
# 2. Them don hang moi
# 3. Xoa don hang theo ma
# 4. Thoat chuong trinh
# Chon chuc nang: 1

# --- Chuc nang 1: Hien thi danh sach don hang ---
# Danh sach don hang hien tai:
#   1. GE001
#   2. GE002
#   3. GE003
# Trường hợp 2: Thêm đơn hàng (có khoảng trắng)

# Copy code
# Chon chuc nang: 2

# --- Chuc nang 2: Them don hang moi ---
# Nhap ma don hang moi:   ge004
# Da them don hang: GE004
# Danh sach sau khi them: ['GE001', 'GE002', 'GE003', 'GE004']
# Trường hợp 3: Xóa đơn hàng không tồn tại

# Copy code
# Chon chuc nang: 3

# --- Chuc nang 3: Xoa don hang theo ma ---
# Nhap ma don hang can xoa: GE999
# Khong tim thay ma don hang GE999 can xoa!
# Trường hợp 4: Nhập sai menu

# Copy code
# Chon chuc nang: abc
# Lua chon khong hop le, vui long nhap lai!
# Tổng Hợp Edge Cases Đã Xử Lý
# Edge Case

# Mô tả

# Xử lý

# Bẫy 1

# Khoảng trắng thừa / viết thường

# strip() + upper()

# Bẫy 2

# Xóa mã không tồn tại

# Kiểm tra not in order_list

# Bẫy 3

# Nhập sai lựa chọn menu

# Kiểm tra isdigit() và 1-4