student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)


#  student_name.strip() không làm thay đổi trực tiếp biến student_name
#    Vì string trong Python là immutable (bất biến),
#    strip() chỉ trả về một chuỗi mới đã loại bỏ khoảng trắng,
#    nhưng nếu không gán lại thì giá trị cũ không thay đổi.

# student_name.title() không tạo ra "Nguyen Van A"
#    Vì title() cũng chỉ trả về chuỗi mới,
#    và trong code cũ không gán lại nên kết quả bị bỏ qua.
#    Ngoài ra cần strip() trước để loại bỏ khoảng trắng trước khi format.

# student_code.upper() không chuyển thành chữ hoa
#    Vì upper() tạo chuỗi mới nhưng không được gán lại biến,
#    nên giá trị gốc vẫn giữ nguyên.

# email.lower() không chuyển thành chữ thường
#    Vì lower() cũng trả về chuỗi mới, không thay đổi trực tiếp biến gốc.

# Kết luận:
#    Muốn các phương thức chuỗi có hiệu lực, cần gán lại kết quả: