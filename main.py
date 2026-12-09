"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Hiển thị lịch sử hóa đơn, tổng điểm và hạng thẻ."""
    if len(bills) == 0:
        print("Chưa có hóa đơn nào.")
    else:
        for i in range(len(bills)):
            print(f"{i + 1}. {money(bills[i])}")
        points = total_points(bills)
        print(f"Điểm: {points} - Hạng: {tier(points)}")


def create_bills(bills):
    """Nhập và thêm một hóa đơn mới."""
    amount_text = input("Số tiền hóa đơn (đồng): ")
    try:
        bill = add_bill(bills, amount_text)
        points = total_points(bills)
        print(f"Đã thêm hóa đơn {money(bill)}. Điểm mới: {points}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def count_menu(bills):
    """Nhập ngưỡng và đếm số hóa đơn từ ngưỡng trở lên."""
    threshold_text = input("Ngưỡng (đồng): ").strip()
    if not threshold_text.isdigit() or int(threshold_text) <= 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
    else:
        threshold = int(threshold_text)
        count = count_big(bills, threshold)
        print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def max_bills(bills):
    """Hiển thị hóa đơn có số tiền lớn nhất."""
    bill = largest(bills)
    if bill is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {money(bill)}")


def main():
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_history(bills)
        elif choice == "2":
            create_bills(bills)
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            max_bills(bills)
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
