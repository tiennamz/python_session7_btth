raw_input = "   nGuyen vaN aN  ;  2004   "
menu = '''

===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================

'''
while True:
    print(menu)
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    infor = raw_input.split(";")
    full_name = infor[0].strip().title()
    year_of_birth = int(infor[1].strip())
    age = 2026 - year_of_birth
    match choice:
        case 1:
            print("Chuỗi dữ liệu gốc hiện tại:")
            print(raw_input)
        
        case 2:
            infor = raw_input.split(";")
            full_name = infor[0].strip().title()
            year_of_birth = int(infor[1].strip())
            age = 2026 - year_of_birth
            
            print()
            print("[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
            print(f"Họ và tên: {full_name}")
            print(f"Tuổi hiện tại: {age}")
        case 3:
            infor_name = full_name.split(" ")
            first_name = infor_name[0].lower()
            middle_name = infor_name[1].lower()
            last_name = infor_name[-1].lower()
            
            email = first_name + middle_name[0] + last_name + "@company.com"
            id = last_name.upper() + str(year_of_birth)[2:]
            
            print()
            print("=" * 40)
            print(f"{" ":<11}THẺ THÀNH VIÊN MỚI{" ":<11}")
            print("=" * 40)
            print(f"Họ và tên{" ":<3}: {full_name}")
            print(f"Mã ID{" ":<7}: {id}")
            print(f"Email{" ":<7}: {email}")
            print("=" * 40)
            
        case 4: 
            print("Chương trình đã dừng!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")