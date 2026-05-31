# Input:
# - Chuỗi dữ liệu nhân sự raw_data (str)
# - Lựa chọn menu từ người dùng
# - Mã nhân viên cần tìm kiếm (str)

# Output:
# - Hiển thị dữ liệu gốc
# - Báo cáo nhân sự đã được chuẩn hóa
# - Kết quả tìm kiếm nhân viên theo mã ID
# - Thông báo lỗi khi nhập sai

# Giải pháp:
# - Tách nhân viên bằng dấu |
# - Tách thông tin từng nhân viên bằng dấu ;
# - Chuẩn hóa:
#   + ID: upper()
#   + Họ tên: title()
#   + Phòng ban: upper()
#   + Số điện thoại:
#       * Xóa dấu -
#       * Nếu chỉ chứa số -> che 6 số đầu
#       * Nếu chứa ký tự khác -> Invalid Format
# - Dùng vòng lặp while để tạo menu
# - Khi tìm kiếm: strip() và upper() trước khi so sánh

# Thuật toán:
# 1. Hiển thị menu.
# 2. Nhận lựa chọn.
# 3. Nếu chọn 1 -> hiển thị dữ liệu gốc.
# 4. Nếu chọn 2 -> chuẩn hóa dữ liệu và in báo cáo.
# 5. Nếu chọn 3 -> nhập ID và tìm kiếm.
# 6. Nếu chọn 4 -> thoát chương trình.
# 7. Nếu nhập sai -> báo lỗi và quay lại menu.


raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

employees = []
while True:
    choice = int(input("""===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
                    \n1. Hiển thị chuỗi dữ liệu gốc
                    \n2. Chuẩn hóa dữ liệu và in báo cáo
                    \n3. Tìm kiếm nhân viên theo mã ID
                    \n4. Thoát chương trình"""))
    match(choice):
        case 1:
            print(raw_data)
        
        case 2:
            employee_raw_data = raw_data.split("|")
            employees.clear()
            for employee_data in employee_raw_data:
                data = employee_data.split(";")
                
                id = data[0].strip().upper()
                name = data[1].strip().title()
                phone = data[2].replace("-", "").strip()
                if not phone.isdigit():
                    phone = "Sai kieu du lieu"
                else:
                    phone = "*" * 6 + phone[-4:]
                department = data[3].strip()
            
                employees.append({
                    "id": id,
                    "name": name,
                    "phone": phone,
                    "department": department
                })
            print("\n===== BÁO CÁO NHÂN SỰ =====")
            print(f"{'ID':<12}{'HỌ TÊN':<25}{'SĐT':<15}{'PHÒNG BAN':<15}")

            for employee in employees:
                print(
                    f"{employee['id']:<12}"
                    f"{employee['name']:<25}"
                    f"{employee['phone']:<15}"
                    f"{employee['department']:<15}"
                )
        case 3:
            search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

            found = False

            for employee in employees:
                if employee["id"] == search_id:
                    print("\nTHÔNG TIN NHÂN VIÊN")
                    print(f"ID: {employee['id']}")
                    print(f"Họ tên: {employee['name']}")
                    print(f"SĐT: {employee['phone']}")
                    print(f"Phòng ban: {employee['department']}")
                    found = True
                    break

            if not found:
                print("Không tìm thấy nhân viên")
        case 4:
            break