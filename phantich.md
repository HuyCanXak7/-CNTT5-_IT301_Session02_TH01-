PHÂN TÍCH BÀI TOÁN GHTK
1. Input / Output
Chức năng 1: Xem danh sách đơn và tổng tiền.
Chức năng 2: Nhập thông tin và thêm đơn, báo lỗi nếu dữ liệu sai hoặc trùng mã.
Chức năng 3: Nhập mã, tìm đơn và đếm số lần so sánh.
Chức năng 4: Nhập quận và đếm số đơn.
Chức năng 5: Thoát chương trình.
2. Luồng chương trình

Khởi tạo danh sách → Hiển thị menu → Nhập lựa chọn → Thực hiện chức năng → Quay lại menu hoặc thoát.

3. Số lần so sánh

Với 5 đơn:

Đầu danh sách: 1 lần.
Cuối danh sách: 5 lần.
Không tìm thấy: 5 lần.

Với n đơn: Tốt nhất 1 lần, xấu nhất n lần.

4. Độ phức tạp Big-O
Chức năng	Big-O
Xem danh sách	O(n)
Thêm đơn	O(n)
Tra cứu	O(n)
Đếm theo quận	O(n)
5. Xử lý lỗi

Kiểm tra mã trùng, dữ liệu trống, tiền không hợp lệ và lựa chọn menu sai. Không làm thay đổi danh sách khi thêm thất bại.