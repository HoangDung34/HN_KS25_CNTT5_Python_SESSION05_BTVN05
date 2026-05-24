'''
1. Phân tích và thiết kế giải pháp
    1.1. input/output
        input: chọn menu (int), nhập số chi nhánh (int), nhập số lớp (int), nhập số học viên (int)
        output: 
            Tổng số học viên của từng chi nhánh
            Chi nhánh có tổng số học viên cao nhất
            Danh sách các lớp có sĩ số dưới 10 học viên
            Thông báo nếu không có lớp nào dưới 10 học viên
            hướng dẫn sử dụng
    1.2. Đề xuất giải pháp
        sử dụng while True để lặp
        dùng for để duyệt qua từng chi nhánh từng lớp
        kiểm tra dữ liệu hợp lệ
            Nhập số học viên âm
                hiện thông báo: Số học viên của một lớp không thể là số âm
            Nhập lựa chọn menu không hợp lệ
                hiện thông báo: phải nhập trong khoảng 1 -> 3
        các bước thực hiện
            Chức năng 1:
                nhập số lượng chi nhánh
                lặp qua chi nhánh:
                    nhập số lớp
                    nhập số lượng học viên
                    tính tổng học viên chi nhánh
                    kiểm tra
            chức năng 2:
                Hệ thống hiển thị mô tả ngắn gọn về cách nhập dữ liệu và quy tắc thống kê
            Chức năng 3:
                hệ thống hiển thị thông báo: “Thoát chương trình” và dừng lại
    1.3. Thiết kế thuật toán: Pseudocode 
        lặp vô hạn
            hiện menu
            nhập lựa chọn

            nếu chọn == 1
                nhập số chi nhánh
                tạo danh sách luu tổng học viên

                lặp từng chi nhánh
                    nhập số lớp

                    lặp từng lớp
                        nhập số học viên

                        nếu âm -> nhập lại
                        ngược lại break

                        cộng vào biến tổng

                        nếu < 10 ->  Hiển thị lớp dưới 10 học viên

                hiện thị tổng học viên chi nhánh

                nếu > 10:
                    Hiển thị không có lớp dưới 10 học viên

                nếu tổng sinh viên > max
                    max = tổng sinh viên

                hiển thị chi nhánh có nhiều sinh viên nhất

            chọn == 2:
                in ra hướng dẫn
            chọn == 3:
                hiện thông báo
                kết thúc chương trình
'''
# 2. Triển khai code
while True:
    print("==== MENU ====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = int(input("Nhạp lựa chọn: "))

    if choice == 1:
        brach_input = int(input("Nhập số lượng chi nhánh: "))

        max_student = 0
        top_branch = 0

        for i in range(1, brach_input + 1):
            print(f"Chi nhánh {i}: ")

            class_input = int(input("Nhập số lượng lớp học: "))

            total_student = 0
            has_class_low = False

            for j in range(1, class_input + 1):
                print(f"Lớp {j}: ")

                while True:
                    student_quantity = int(input("Nhập số lượng sinh viên: "))

                    if student_quantity < 0:
                        print("Không được nhập số âm!")
                    else:
                        break

                total_student += student_quantity

                if student_quantity < 10:
                    print(f"Lớp {j} dưới 10 học viên")
                    has_class_low = True
            
            print(f"Tổng học viên của chi nhánh {i}: {total_student}")

            if has_class_low == False:
                print("Không có lớp nào dưới 10 học viên")
                
                if total_student > max_student:
                    max_student = total_student
                    top_branch = i
            
        print("--- BÁO CÁO THỐNG KÊ ---")
        print(f"Chi nhánh có tổng số học viên cao nhất: chi nhánh {top_branch}")
        print(f"số học viên chi nhánh {top_branch}: {max_student}")
    
    elif choice == 2:
        print("--- HƯỚNG DẪN ---")
        print("1. nhập dữ liệu chi nhánh")
        print("2. Nhập số lớp")
        print("3. nhập số sinh viên trong lớp")

    elif choice == 3:
        print("Kết thúc chương trình!!!")
        break

    else:
        print("Lựa chọn không hợp lệ. chọn từ 1 -> 3 !!!")



