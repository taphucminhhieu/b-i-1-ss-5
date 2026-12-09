"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau.
Các hàm tính toán viết bằng đệ quy, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được số tiền // 10000 điểm. Dùng đệ quy."""
    if len(bills) == 0:
        return 0
    else:
        points = bills[0] // 10000
        return points + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có số tiền lớn hơn hoặc bằng threshold bằng đệ quy."""
    if len(bills) == 0:
        return 0
    else:
        if bills[0] >= threshold:
            return 1 + count_big(bills[1:], threshold)
        else:
            return count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy; lịch sử rỗng trả None."""
    if len(bills) == 0:
        return None
    elif len(bills) == 1:
        return bills[0]
    else:
        largest_rest = largest(bills[1:])
        if bills[0] > largest_rest:
            return bills[0]
        else:
            return largest_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử và trả về số tiền vừa thêm."""
    amount_text = str(amount_text).strip()

    if not amount_text.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    elif int(amount_text) < 1000 or int(amount_text) > 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    else:
        bill = int(amount_text)
        bills.append(bill)
        return bill


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm."""
    if points >= 200:
        return "Kim cương"
    elif points >= 100:
        return "Vàng"
    elif points >= 50:
        return "Bạc"
    else:
        return "Thành viên"
