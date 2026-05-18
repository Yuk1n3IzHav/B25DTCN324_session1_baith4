student_name = input("Nhập tên sinh viên: ")
student_age = int(input("Nhập tuổi: "))
average_score = float(input("Nhập điểm trung bình: "))

bonus_score = average_score + 0.5

print("--- Thông tin sinh viên ---")
print(f"Tên sinh viên: {student_name}")
print(f"Tuổi: {student_age}")
print(f"Điểm trung bình: {average_score}")
print(f"Điểm sau thưởng: {bonus_score}")