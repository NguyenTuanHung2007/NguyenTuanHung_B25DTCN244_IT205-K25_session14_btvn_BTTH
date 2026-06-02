def is_numeric(val):
    if not val:
        return False
    return val.replace('.', '', 1).isdigit()

def display_grades(book):
    if not book:
        print("Hệ thống chưa có dữ liệu học sinh")
        return
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<20} | {'Điểm Toán':<10} | {'Điểm Anh':<10} | {'ĐTB'}")
    print("-" * 70)
    for student in book:
        math, eng = student["info"]
        avg = (math + eng) / 2
        print(f"{student['id']:<6} | {student['name']:<20} | {math:<10} | {eng:<10} | {avg:.2f}")
    print("-" * 70)

def add_student(book):
    while True:
        s_id = input("Nhập mã học sinh mới: ").strip()
        is_duplicate = False
        for s in book:
            if s["id"] == s_id:
                is_duplicate = True
                break
        if is_duplicate:
            print(f"Lỗi: Mã học sinh {s_id} đã tồn tại, vui lòng nhập mã khác")
        else:
            break
            
    name = input("Nhập tên học sinh: ").strip()
    
    math_in = input("Nhập điểm Toán: ")
    eng_in = input("Nhập điểm Anh: ")
    
    if is_numeric(math_in) and is_numeric(eng_in):
        math = float(math_in)
        eng = float(eng_in)
        if 0 <= math <= 10 and 0 <= eng <= 10:
            new_student = {
                "id": s_id,
                "name": name,
                "info": (math, eng)
            }
            book.append(new_student)
            print(f"Thành công: Đã thêm học sinh {s_id} vào hệ thống")
        else:
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10")
    else:
        print("Lỗi: Điểm số phải là một con số")

def update_scores(book):
    s_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    found_student = None
    for s in book:
        if s["id"] == s_id:
            found_student = s
            break
            
    if found_student:
        math_in = input("Nhập điểm Toán mới: ")
        eng_in = input("Nhập điểm Anh mới: ")
        
        if is_numeric(math_in) and is_numeric(eng_in):
            new_math = float(math_in)
            new_eng = float(eng_in)
            if 0 <= new_math <= 10 and 0 <= new_eng <= 10:
                found_student["info"] = (new_math, new_eng)
                print(f"Thành công: Đã cập nhật điểm cho học sinh {s_id}")
            else:
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10")
        else:
            print("Lỗi: Điểm số phải là một con số")
    else:
        print(f"Lỗi: Không tìm thấy mã học sinh {s_id}")

def delete_student(book):
    s_id = input("Nhập mã học sinh cần xóa: ").strip()
    found_index = -1
    for i in range(len(book)):
        if book[i]["id"] == s_id:
            found_index = i
            break
            
    if found_index != -1:
        book.pop(found_index)
        print(f"Thành công: Đã xóa hồ sơ học sinh {s_id} khỏi hệ thống")
    else:
        print(f"Lỗi: Không tìm thấy mã học sinh {s_id}")

def main():
    grade_book = [
        {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
        {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
    ]
    
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ")
        
        if choice == "1":
            display_grades(grade_book)
        elif choice == "2":
            add_student(grade_book)
        elif choice == "3":
            update_scores(grade_book)
        elif choice == "4":
            delete_student(grade_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống, hẹn gặp lại")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")

if __name__ == "__main__":
    main()