
from don_hang import (
    make_orders,
    display_orders,
    add_order,
    search_order,
    count_by_district,
    format_money
)


def show_menu():
    """Hiển thị menu chính."""
    print("\n===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def main():
    orders = make_orders()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in ["1", "2", "3", "4", "5"]:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        # Chức năng 1: Xem danh sách.
        if choice == "1":
            for line in display_orders(orders):
                print(line)

        # Chức năng 2: Thêm đơn.
        elif choice == "2":
            code = input("Nhập mã đơn: ")
            name = input("Nhập người nhận: ")
            district = input("Nhập quận: ")
            cod = input("Nhập tiền thu hộ: ")

            try:
                add_order(orders, code, name, district, cod)

                normalized_code = code.strip().upper()

                print(f"Đã thêm đơn {normalized_code}. Hiện có {len(orders)} đơn.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Tra cứu đơn.
        elif choice == "3":
            code = input("Nhập mã đơn: ")

            order, comparisons = search_order(orders, code)
            normalized_code = code.strip().upper()

            if order is not None:
                print(
                    f"Tìm thấy: {order[0]} | {order[1]} | "
                    f"{order[2]} | {format_money(order[3])} "
                    f"(đã so sánh {comparisons} mã)."
                )
            else:
                print(
                    f"Không tìm thấy đơn {normalized_code} "
                    f"(đã so sánh {comparisons} mã)."
                )

        # Chức năng 4: Đếm đơn theo quận.
        elif choice == "4":
            district = input("Nhập tên quận: ").strip()

            count = count_by_district(orders, district)

            print(f"Quận {district} có {count} đơn.")

        # Chức năng 5: Thoát.
        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
