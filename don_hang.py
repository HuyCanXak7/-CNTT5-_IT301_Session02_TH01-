
SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao danh sách đơn hàng mẫu."""
    return [order.copy() for order in SAMPLE_ORDERS]


def format_money(amount):
    """Định dạng tiền theo kiểu 1.250.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def display_orders(orders):
    """Trả về danh sách đơn và tổng tiền thu hộ."""
    total = 0
    result = []

    for index, order in enumerate(orders, start=1):
        code, name, district, cod = order
        total += cod

        result.append(
            f"{index}. {code} | {name} | {district} | {format_money(cod)}"
        )

    result.append(
        f"Tổng: {len(orders)} đơn, thu hộ {format_money(total)}"
    )

    return result


def add_order(orders, code, name, district, cod):
    """
    Thêm đơn hàng mới.

    Raises:
        ValueError: Mã đơn trống.
        ValueError: Mã đơn đã tồn tại.
        ValueError: Người nhận trống.
        ValueError: Quận trống.
        ValueError: Tiền thu hộ không phải số nguyên không âm.
    """
    code = str(code).strip().upper()
    name = str(name).strip()
    district = str(district).strip()

    if not code:
        raise ValueError("Mã đơn không được để trống.")

    # Kiểm tra mã đơn trùng.
    for order in orders:
        if order[0].upper() == code:
            raise ValueError("Mã đơn đã tồn tại.")

    if not name:
        raise ValueError("Người nhận không được để trống.")

    if not district:
        raise ValueError("Quận không được để trống.")

    # Không chấp nhận số thực, chuỗi chữ hoặc số âm.
    if isinstance(cod, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    if isinstance(cod, int):
        cod_value = cod
    elif isinstance(cod, str):
        cod_text = cod.strip()

        if not cod_text or not cod_text.isdigit():
            raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

        cod_value = int(cod_text)
    else:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    if cod_value < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm.")

    orders.append([code, name, district, cod_value])


def search_order(orders, code):
    """
    Tìm đơn hàng bằng tìm kiếm tuần tự.

    Trả về:
        (đơn hàng, số lần so sánh mã).
        Nếu không tìm thấy, đơn hàng là None.
    """
    code = str(code).strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1

        if order[0].upper() == code:
            return order, comparisons

    return None, comparisons


def count_by_district(orders, district):
    """Đếm số đơn thuộc một quận, không phân biệt hoa thường."""
    district = str(district).strip().casefold()
    count = 0

    for order in orders:
        if order[2].casefold() == district:
            count += 1

    return count
