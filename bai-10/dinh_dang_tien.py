"""Định dạng số tiền hiển thị trên biên lai chuyển tiền ví MoMo."""


def format_money(amount):
    """Chuỗi số tiền nguyên amount có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"; số âm có dấu "-" ở đầu."""
    if amount < 0:
      return "-" + format_money(amount * -1)
    if amount < 1000:
      return str(amount)   # phải trả về string để còn nối chuỗi
    head = amount // 1000 # phần đầu chia lấy nguyên để giảm lần lượt
    tail = amount % 1000 # phần cuối chia lấy dư để chia thành 3 số 1 nhóm

    tail_part = str(tail)
    if tail < 10:   # mấu chốt ko thể chuyển luôn tail thành str là để còn so sánh đc dữ liệu như này
      tail_part = "00" + tail_part    # nghĩa khi chia 1005 % 1000 còn 5 rồi chứ ko phải lấy 005, phép chia mà, có phải slice đâu
    elif tail < 100:                  # nhớ phải elif, chứ nếu là if là ăn luôn 2 cái đấy
      tail_part = "0" + tail_part     # tương tự nếu là 1036 đi thì chia dư lấy 36 chứ ko phải 036
    return format_money(head) + "." + tail_part   # phải truyền vào head nhớ, truyền vào amount là nó lặp vô hạn đấy
# print(format_money(1234567))


def receipt_line(name, amount):
    """Dòng biên lai: tên người nhận đã bỏ khoảng trắng thừa và số tiền kèm "đ"; tên trống ghi "Không rõ người nhận"."""
    name = " ".join(name.split())   # tại sao ko dùng strip cho nhanh, vì đâu có xóa đc khoảng trắng các từ đóa, sv đin
    if name == "":
      name = "Không rõ người nhận"
    return f"Chuyển tiền cho {name}: {format_money(amount)}đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))