

# Kiểu dữ liệu của chi nhánh là int , kiểu dữ liệu số học viên đi học là int
# output là lớp học ổn định , lớp học vắng toàn bộ, bỏ qua đánh giá trạng thái , lớp ần được nhắc nhở theo dõi
# Sử dụng vòng lặp là trước tiên tạo một biến bắt người nhập chi nhánh , rồi sử dụng vòng lặp for
# Thì sẽ bắt nó hiển thị chi nhánh 
# rồi yêu cầu nhập sinh viên lớp , mà mỗi chi nhánh chỉ có 2 lớp thôi m nên sử dụng vòng for class room in range ( 1 , 3)
# và cho người nhập só sinh viên , và tạo một vòng lặp while để yêu cầu nhập , nếu nhập < 0 thì bắt tiếp tục nhập và thông báo lỗi
# Còn nhập đúng thì break ra các điều kiện,
# nếu học sinh > 20 thì lớp học ổn định
# nếu học sinh == 0 thì vắng toàn bộ  bỏ qua đánh giá trạng thái và continue
# nếu < 20 thì lớp cần được nhắc nhở theo dõi


branch_count = int(input('Nhập dữ liệu điểm danh theo từng chi nhánh:'))


for branch in range ( 1 , branch_count + 1 ):
    print(f'Chi nhánh {branch}:')
    for classroom in range ( 1 , 3 ):

        while True:
            students = int(input(f'Nhập số học viên đi học của lớp {classroom}:'))

            if students < 0:
                print('Số học viên không hợp lệ.Vui lòng nhập lại.')
            else:
                break

        if students > 20:
            print(f'Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định')
        elif students == 0:
            print(f'Chi nhánh {branch} - Lớp {classroom}: Lớp vắng toàn bộ , bỏ qua đánh giá trạng thái')
            continue
        elif students < 20:
            print(f'Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi')


