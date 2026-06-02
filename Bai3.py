#Phân tích
# input: student_id,name,math_score,english_score
# ouput:thông báo cập nhật,thêm,xóa thành công,thông tin sinh viên,đánh giá 
# việc tách ra thành nhiều hàm nhỏ khiến cho hệ thống code trở nên sạch và gọn hơn,dễ đọc hơn, có thể tái sử dụng nhiều lần thay vì dồn hết vào một file
students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]
def check_score(Score_grade):
    try:
        float(Score_grade)
        if float(Score_grade) >10 or float(Score_grade) < 0:
            print('Điểm số không hợp lệ,chỉ được nằm trong khoảng 0-10')
            return False
        return True
    except ValueError:
        print('đây không phải là số')
        return False
def display_student():
    print("danh sách học sinh")
    for i,name in enumerate(students):
        print(f'{i+1}. Mã: {name['student_id']} | Tên: {name['name']} | Toán: {name['math_score']} | Tiếng anh: {name['english_score']}')
def add_student():
        while True:
            New_student_id = input('Nhập mã sinh viên mới: ').strip().upper()
            for i in students:
                if New_student_id == i['student_id']:
                    print('Mã học sinh đã tồn tại')
            else:
                    break
        New_student_name = input('Nhập tên học sinh mới: ').strip().title()
        while True:
            Math_score_new = input('Nhập điểm toán của học sinh mới: ')
            if check_score(Math_score_new):
                break
        while True:
            English_score_new = input('Nhập điểm tiếng anh của học sinh: ')
            if check_score(English_score_new):
                break
        students.append({
            'student_id' : New_student_id,
            'name': New_student_name,
            'math_score' : Math_score_new,
            'english_score' : English_score_new
        })
        print('Đã thêm học sinh thành công')
def find_student_by_id(student_list,student_id):
    for index,name in enumerate(students):
        if name['student_id'] == student_id:
            return index
    return -1
def update_student():
    Update_student = input('Nhập mã học sinh cần cập nhật: ').strip().upper()
    index_student = find_student_by_id(students,Update_student)
    if index_student != -1:
        while True:
            Math_score_update = input('Nhập điểm toán của học sinh mới: ')
            if check_score(Math_score_update):
                break
        while True:
            English_score_update = input('Nhập điểm tiếng anh của học sinh: ')
            if check_score(English_score_update):
                break
        students[index_student]['math_score'] = Math_score_update
        students[index_student]['english_score'] = English_score_update
        print('Cập nhật học sinh thành công')
    else:
        print('Không tìm thấy học sinh')
def get_rank(avg_score):
    if avg_score >= 8.0:
        return 'Giỏi'
    elif 6.5 < avg_score < 8.0:
        return 'Khá'
    elif 5.0 < avg_score < 6.5:
        return 'Trung bình'
    else:
        return 'Yếu'
def evaluate_students():
    avg_score = 0
    for i in students:
        avg_score = (i['math_score'] + i['english_score'])/2
        print(f'Mã: {i['student_id']} | Tên: {i['name']} | ĐTB: {avg_score} | Xếp loại:{get_rank(avg_score)}')
def main():
    while True:
        print('===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====')
        print('1. Hiển thị danh sách học viên')
        print('2. Thêm học viên mới')
        print('3. Cập nhật điểm thi theo mã học viên')
        print('4. Đánh giá học lực của toàn bộ học viên')
        print('5. Thoát chương trình')
        Choice = input('Nhập lựa chọn của bạn: ')
        match Choice:
            case '1':
                display_student()
            case '2':
                add_student()
            case '3':
                update_student()
            case '4':
                evaluate_students()
            case '5':
                print('Cảm ơn bạn đã sử dụng hệ thống!')
                break
main()
