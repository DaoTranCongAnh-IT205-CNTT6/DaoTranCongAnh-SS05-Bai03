# Phân tích và thiết kế giải pháp: 
# input: số lượng phòng học cần kt (int), Số hàng ghế của từng phòng (int), Số ghế trên mỗi hàng (int)
# output: th1: nếu tất cả đề hợp lệ: in ra sơ đồ chỗ ngồi của các phòng học
# th 2: Số lượng phòng không hợp lệ: in ra "Số lượng phòng học không hợp lệ" 
# th 3: Số hàng hoặc số ghế không hợp lệ : in ra "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này" sau đó bỏ qua phòng học đó và chuyển sang phòng tiếp theo.
# th 4: Phòng quá lớn : in ra "Phòng quá lớn. Dừng nhập dữ liệu" 
# Đề xuất giải pháp: Sử dụng vòng lặp for để duyệt từng phòng học, 
# kết hợp vòng lặp lồng nhau để in sơ đồ ghế bằng ký tự * theo số hàng và số ghế được nhập.
# Trước khi in, kiểm tra dữ liệu hợp lệ bằng câu lệnh if, 
# nếu dữ liệu ≤ 0 thì bỏ qua phòng, còn nếu số hàng hoặc số ghế > 10 thì dừng toàn bộ chương trình.
# Pseudocode:
'''Bắt đầu chương trình

Nhập room_count

Nếu room_count <= 0 thì
    In "Số lượng phòng học không hợp lệ"
    Kết thúc chương trình

Lặp room từ 1 đến room_count

    In "Phòng học", room

    Nhập row_count
    Nhập seat_count

    Nếu row_room_count <= 0 hoặc seat_row_room_count <= 0 thì
        In "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
        Tiếp tục phòng tiếp theo

    Nếu row_room_count > 10 hoặc seat_row_room_count > 10 thì
        In "Phòng quá lớn. Dừng nhập dữ liệu"
        Kết thúc chương trình

    Lặp i từ 1 đến row_count
        Lặp j từ 1 đến seat_count
            In "*", không xuống dòng
        Xuống dòng

Kết thúc vòng lặp

Kết thúc chương trình
'''
# Triển khai code: 

room_count = int(input("Nhập vào số lượng phòng học cần kt: "))

if (room_count <= 0):
    print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
else:
    for room in range(1, room_count + 1):
        print(f"Phòng học {room}:")

        row_room_count = int(input("Nhập vào số hàng ghế của phòng: "))
        seat_row_room_count = int(input("Nhập vào số lượng ghế từng hàng: "))

        if(row_room_count <= 0 or seat_row_room_count <= 0):
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        elif(row_room_count > 10 or seat_row_room_count > 10):
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        else:
            for i in range(1,row_room_count+1):
                for j in range(1,seat_row_room_count+1):
                    print("*", end=" ")
                print()