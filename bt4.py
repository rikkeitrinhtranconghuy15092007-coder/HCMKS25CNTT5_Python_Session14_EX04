# HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY
student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    """Tính điểm trung bình của một sinh viên"""
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def get_rank(avg):
    """Phân loại học lực"""
    if avg >= 8.0:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def find_student_by_id(records, student_id):
    """Tìm sinh viên theo mã, trả về index hoặc -1"""
    student_id = student_id.strip().upper()
    for i, student in enumerate(records):
        if student["student_id"] == student_id:
            return i
    return -1


def validate_score(score_input):
    """Kiểm tra điểm số hợp lệ"""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return score
        else:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
            return None
    except ValueError:
        print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        return None


def display_grades(records):
    """Chức năng 1: Xem bảng điểm và học lực"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, 1):
        avg = calculate_average(student)
        rank = get_rank(avg)
        print(f"{i}. [{student['student_id']}] {student['name']} | "
              f"Toán: {student['math']} | Lý: {student['physics']} | "
              f"Hóa: {student['chemistry']} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")


def update_student_score(records):
    """Chức năng 2: Cập nhật điểm thi sinh viên"""
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    student_id = input("Nhập mã sinh viên cần cập nhật: ")
    index = find_student_by_id(records, student_id)

    if index == -1:
        print(f"Không tìm thấy sinh viên mang mã {student_id.strip().upper()} trong hệ thống!")
        return

    student = records[index]
    print(f"Đang cập nhật cho sinh viên: {student['name']}")

    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ", end="")
    subject_choice = input().strip()

    subject_map = {"1": "math", "2": "physics", "3": "chemistry"}
    if subject_choice not in subject_map:
        print("Lựa chọn môn học không hợp lệ!")
        return

    subject_key = subject_map[subject_choice]

    while True:
        new_score = input("Nhập điểm mới: ")
        score = validate_score(new_score)
        if score is not None:
            student[subject_key] = score
            subject_name = {"math": "Toán", "physics": "Lý", "chemistry": "Hóa"}[subject_key]
            print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{student['name']}' thành {score}.")
            break


def generate_report(records):
    """Chức năng 3: Báo cáo thống kê (Đỗ/Trượt)"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    passed = sum(1 for s in records if calculate_average(s) >= 5.0)
    failed = total - passed

    pass_rate = (passed / total * 100) if total > 0 else 0
    fail_rate = (failed / total * 100) if total > 0 else 0

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {pass_rate:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {fail_rate:.2f}%)")
    print("----------------------")


def find_valedictorian(records):
    """Chức năng 4: Tìm sinh viên Thủ khoa"""
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    best_student = max(records, key=calculate_average)
    best_avg = calculate_average(best_student)

    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {best_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")


def display_menu():
    """Hiển thị menu"""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")


def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_grades(student_records)
        elif choice == "2":
            update_student_score(student_records)
        elif choice == "3":
            generate_report(student_records)
        elif choice == "4":
            find_valedictorian(student_records)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
    
    
# (1) PHÂN TÍCH THIẾT KẾ HÀM
# Tên hàm: calculate_average(student)
# Input: student (dictionary)
# Output: float (điểm trung bình)
# Mô tả:

# Tính (math + physics + chemistry) / 3
# Dùng chung cho các chức năng 1, 3, 4 để tránh lặp code.


# Tên hàm: display_grades(records)
# Input: records: list
# Output: None (chỉ in ra màn hình)
# Mô tả (Pseudocode):
# textif records rỗng → thông báo
# for mỗi sinh viên:
#     avg = calculate_average(student)
#     rank = get_rank(avg)
#     in dòng bảng điểm

# Tên hàm: get_rank(avg)
# Input: float
# Output: str ("Giỏi", "Khá", "Trung bình", "Yếu")
# Mô tả: Phân loại theo ngưỡng điểm.

# Tên hàm: update_student_score(records)
# Input: records: list
# Output: None
# Mô tả (Pseudocode):
# textNhập mã SV → chuẩn hóa upper + strip
# Tìm sinh viên bằng find_student_by_id()
# Nếu không tìm thấy → báo lỗi
# Chọn môn (1,2,3)
# Nhập điểm mới → validate_score() (vòng lặp đến khi hợp lệ)
# Cập nhật điểm tương ứng

# Tên hàm: find_student_by_id(records, student_id)
# Input: records, student_id
# Output: int (index) hoặc -1
# Mô tả: Duyệt list tìm mã, trả index.

# Tên hàm: validate_score(score_input)
# Input: str
# Output: float hoặc None
# Mô tả: Kiểm tra là số, nằm trong [0,10].

# Tên hàm: generate_report(records)
# Input: records: list
# Output: None
# Mô tả: Đếm qua/trượt, tính phần trăm.

# Tên hàm: find_valedictorian(records)
# Input: records: list
# Output: None
# Mô tả: Tìm sinh viên có ĐTB cao nhất.

# Lý do thiết kế:

# Mỗi hàm chỉ làm một trách nhiệm (Single Responsibility).
# Hàm phụ trợ (calculate_average, validate_score, find_student_by_id, get_rank) giúp tái sử dụng code, dễ bảo trì.
# Tránh spaghetti code như yêu cầu của Trưởng phòng IT.