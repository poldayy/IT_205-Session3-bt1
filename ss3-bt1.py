#  biến total_budget không cộng dồn được mà chỉ giữ lại giá trị của lần nhập cuối cùng là vì nó sẽ được làm mới mỗi khi vòng lặp chạy lại nên nó chỉ lưu được giá trị cuối cùng chứ không cộng dồn
# để khắc phục tình trạng này thì ta khai báo biến ngoài vòng lặp

print("─── PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ───")

# Khởi tạo chiếc hộp đựng tổng tiền
total_budget = 0

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)

    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("→ KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")