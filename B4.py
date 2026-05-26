print("---- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ----")

# Vòng lặp ép nhập liệu cho đến khi hợp lệ
while True:
    try:
        # Nhập số lượng nhân sự mới
        new_staff_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
        
        # Kiểm tra điều kiện hợp lệ
        if new_staff_count <= 0:
            print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
        else:
            print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_staff_count} nhân sự mới!")
            break  # Thoát vòng lặp khi nhập hợp lệ
    
    except ValueError:
        # Trường hợp nhập không phải số nguyên
        print("[LỖI] Dữ liệu không hợp lệ! Vui lòng nhập một số nguyên.\n")

print("---- CHƯƠNG TRÌNH KẾT THÚC ----")
