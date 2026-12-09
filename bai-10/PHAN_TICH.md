# Phân tích và thiết kế: định dạng số tiền trên biên lai

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `format_money` | amount (int) | Chuỗi tiền đã đc format, có dấu chấm ngăn cách mỗi nhóm 3 chữ số | Số dưới 1000 giữ nguyên thì giữ nguyên, số có nhóm 0 ở đầu bỏ 0; số âm có dấu thì số rất lớn vẫn định dạng đúng format đc; |
| `receipt_line` | name (str); amount (int) | Biên lai có tên người nhận và số tiền đã định dạng.| Tên thừa khoảng trắng được chuẩn hóa, tên chỉ có dấu cách hoặc rỗng thì gán bằng "Không rõ người nhận"  |

## 2. Ba câu hỏi kiểm tra cho format_money
Trường hợp cơ sở là gì?
Khi amount < 1000, hàm trả về luôn str(amount), giữ nguyên chuỗi đã nhập

Phần ghép từ kết quả nhỏ hơn ra sao?
Chia số tiền thành hai phần: dùng amount % 1000 chia lấy dư để lấy 3 chữ số cuối, phần đầu thì dùng amount // 1000 rồi lại đêm đi chia dư tiếp

Mỗi lần gọi tiến về cơ sở thế nào?
Mỗi lần gọi, amount chia nguyên cho 1000 nên giá trị giảm dần, khi amount < 1000, hàm gặp trường hợp cơ sở và thoát


## 3. Chạy tay format_money(1005000)

| Lời gọi | amount | Phần đầu | Ba chữ số cuối | Trả về |
|---|---:|---:|---:|---|
| 1 | 1005000 | 1005 | 000 | Chờ kết quả lời gọi 2 |
| 2 | 1005 | 1 | 005 | Chờ kết quả lời gọi 3 |
| 3 | 1 | Không có | Không có | "1" |

Bước làm cách viết nhanh ra 1.5.0:
Cách viết nhanh chuyển phần dư thành chuỗi trực tiếp mà không thêm số 0 ở đầu:
1005 % 1000 = 5 lấy "5" thay vì "005"
1005000 % 1000 = 0 lấy "0" thay vì "000"
rồi lại ghép chuỗi lại thành "1.5.0" thay vì "1.005.000"

## 4. Xử lý số âm ở đâu

Xử lý số âm trước khi đệ quy, khi chạy vào if amount < 0, chuyển amount thành số dương rồi đặt vào trong đệ quy với số dương, rồi return dấu - vào đầu kết quả trả về

## 5. Số lời gọi với số có d chữ số

Lấy 1 vd 1 số có 7 chữ số, mỗi lần chia 1000 để lấy ra 3 số cuối thì mất 3 lần gọi để format, tương tự với 10 chứ thì mất 3 lần gọi lấy 3 và 1 lần đến trường hợp cơ sở, tiếp tục thử ngẫm nếu 7/3 đc 2.33333 nma thực tế lại mất 3 lần nên cần làm tròn lên, cuối cùng có thể suy ra công thức tính số lời gọi mặc định là ceil(d/3)


## 6. Độ phức tạp

Độ phức tạp thời gian theo d là O(d), vì lấy ví dụ như trên biến 1005000 thành 1.005.000 Hàm gọi 3 lần, chia số tiền thành các nhóm 3 chữ số: 1 | 005 | 000, số chữ số càng nhiều thì số lần xử lý càng nhiều, d tăng lên 10 thì số lần gọi cũng tăng thêm 4, nên hiểu là d tăng thì độ khó tỉ lệ thuận theo
Độ phức tạp thời gian theo n là O(log n), lấy vd 12334343, log(12334343) xấp xỉ 7.09 + 1 = xấp xỉ 8 đi đúng bằng d, nên nếu tính theo n thì độ phức tạp sẽ là log n
Hai cách ghi đều đúng vì như đã làm ở trên số, nếu n >= 1, d = floor(log(n)) + 1, còn nếu n âm thì sẽ lấy giá trị tuyệt đối rồi cũng có thể áp dụng tương tự