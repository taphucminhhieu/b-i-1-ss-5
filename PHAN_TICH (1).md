# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)         | Kết quả in ra khi hợp lệ                 | Thông báo trong các bẫy                                                                                                                                                                                                        |
| ----------- | ------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1           | không cần nhập               | lịch sử thanh toán bill và điểm        | Tổng điểm 0; đếm ra 0; lớn nhất trả `None`                                                                                                                                                                               |
| 2           | nhập số tiền và điểm mới | tiền và số điểm đã được cật nhập | Hóa đơn dưới 10.000đ. Được 0 điểm; đúng 10.000đ được 1 điểm                                                                                                                                                     |
| 3           | nhập ngưỡng                  | có k hoá đơn từ ngưỡng trờ lên     | Số tiền ngoài 1.000–5.000.000 hoặc không phải số nguyên: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; ngưỡng không phải số nguyên dương: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4           | không cần                     | in hoá đơn lớn nhất, không dùng max   |                                                                                                                                                                                                                                    |
| 5           | không cần                     | `Cảm ơn quý khách. Hẹn gặp lại!`.   |                                                                                                                                                                                                                                    |

## 2. Luồng chương trình

tạo danh sách đơn ban đầu , hiển thị menu chức năng từ 1 -5, dùng match case để kiểm tra lựa chọn  , cho người dùng nhập lựa chọn . Nếu người dùng chọn chức năng 1 , hiển thị danh sách lịch sử thanh toán và điểm . Nếu chọn 2 , cho người dùng số tiền và điểm mới trong và nó sẽ cật nhập vào sau dữ liệu mới . Nếu chọn 3, chọn trước 1 ngưỡng để in hoá đơn .Nếu chọn 4, tìm hoá đơn lớn nhất . Nếu chọn 5, thì thoát chương trình và gửi lời chào

## 3. Ba hàm đệ quy

| Hàm         | Trường hợp cơ sở                                           | Bước đệ quy                                                                                                     | Vì sao dừng                                                                                    |
| ------------ | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| total_points | danh sách rỗng trả về 0                                     | Lấy số tiền đầu chia 10000 để tính điểm xong cộng với kết quả gọi lại hamg bằng phần ds còn lại | Mỗi lần gọi, danh sách giảm đi một phần tử cho đến khi rỗng.                         |
| count_big    | ds rỗng trả về 0                                             | kiểm tra phần tử đầu đạt ngưỡng  thì cộng 1 sau đó gọi lại với bill[1:]                            | Mỗi lần gọi, danh sách giảm đi một phần tử cho đến khi rỗng.                         |
| largest      | ds trả về None : một phần tử tra về chính phần tử đó | Tìm lớn nhất của phần còn lại, so sánh với phần tử đầu và trả về số lớn hơn                      | Mỗi lần gọi, danh sách giảm đi một phần tử cho đến khi còn một phần tử hoặc rỗn |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):


| Lần gọi | Danh sách còn lại | Điểm của phần tử đầu |
| --------- | -------------------- | --------------------------- |
| 1         | [45000,120000,59000] | 4                           |
| 2         | [120000,59000]       | 12                          |
| 3         | [59000]]             | 5                           |
| 4         | []                   | 0                           |

## 4. Hội viên có 5.000 hóa đơn

Khi danh sách có 5.000 hóa đơn, các hàm đệ quy phải gọi lại chính chúng nhiều lần để xử lý từng phần tử. Python có giới hạn độ sâu đệ quy nên đệ quy phù hợp để luyện tập tư duy chia nhỏ bài toán, nhưng với lịch sử có hàng nghìn hóa đơn trong thực tế nên để ý không nên dùng nhiều trong tuỳ trường hợp
