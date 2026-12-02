# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

## 2. Luồng chương trình

1. Khởi tạo sổ quỹ bằng `make_book()`, lấy dữ liệu giao dịch mẫu.
2. Hiển thị menu chính và yêu cầu người dùng chọn chức năng.
3. Nếu chọn 1:
   - Hiển thị menu xem sổ quỹ.
   - Chọn cách 1: Tính số dư sau từng giao dịch bằng `running_balances()` rồi in toàn bộ sổ.
   - Chọn cách 2: Nhập số lượng k, kiểm tra k là số nguyên dương rồi in k giao dịch gần nhất.
4. Nếu chọn 2:
   - Nhập loại giao dịch và số tiền.
   - Gọi `add_tx()` để kiểm tra dữ liệu.
   - Nếu hợp lệ thì thêm giao dịch mới và in mã giao dịch cùng số dư.
   - Nếu không hợp lệ thì in thông báo lỗi, không thay đổi sổ quỹ.
5. Nếu chọn 3:
   - Hiển thị menu báo cáo.
   - Chọn báo cáo 1: Gọi `totals()` để tính tổng thu, tổng chi và số dư cuối.
   - Chọn báo cáo 2: Gọi `top_expenses()` để tìm 3 khoản chi lớn nhất.
6. Nếu chọn 4: Gọi `benchmark()` để đo thời gian tính số dư và kích thước bộ nhớ của sổ quỹ.
7. Nếu chọn 5: Tính số dư cuối, in thông báo chốt ca và kết thúc chương trình.
8. Nếu nhập sai lựa chọn thì in thông báo lỗi và quay lại menu tương ứng.

## 3. Hai cách tính số dư từng dòng

| Cách                         | Số phép cộng với n giao dịch                  | Big-O | Ước tính với 40.000                     |
| ---------------------------- | --------------------------------------------- | ----- | --------------------------------------- |
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n(n+1)/2 lần cập nhật số dư | O(n²) | Khoảng 800 triệu lần cập nhật, rất chậm |
| Một lượt duyệt               | n lần cập nhật số dư                          | O(n)  | 40.000 lần cập nhật, nhanh hơn nhiều    |

Nhận xét:

- Cách cộng lại từ đầu cho mỗi dòng phải tính lại số dư từ giao dịch đầu tiên ở mỗi dòng. Vì vậy, số phép tính tăng theo bình phương số giao dịch.
- Cách một lượt duyệt chỉ cần giữ số dư hiện tại, sau đó cộng tiền thu hoặc trừ tiền chi của từng giao dịch.
- Nên sử dụng cách một lượt duyệt vì có độ phức tạp O(n), tiết kiệm thời gian khi sổ quỹ có nhiều giao dịch.

## 4. Số đo trên máy của bạn

Nhận xét:

- Thời gian tính số dư tăng khi số lượng giao dịch tăng vì chương trình phải duyệt qua nhiều phần tử hơn.
- Hàm `balance()` có độ phức tạp O(n), nên khi số giao dịch tăng gấp đôi thì thời gian thực hiện thường tăng xấp xỉ gấp đôi, tùy vào máy tính và môi trường chạy.
- `sys.getsizeof(book)` đo kích thước bộ nhớ của đối tượng list bên ngoài, chủ yếu là vùng chứa các tham chiếu đến phần tử, không bao gồm toàn bộ bộ nhớ của các list giao dịch bên trong.
- Kết quả đo có thể thay đổi tùy cấu hình máy và phiên bản Python.
