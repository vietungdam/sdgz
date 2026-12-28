from loc_gia import (
    add_product,
    check_price,
    filter_below,
    filter_from,
    filter_in_range,
    format_price,
    make_catalog,
    suggest_by_budget,
    validate_code,
    validate_name,
)


def print_catalog(items):
    for i, (price, code, name) in enumerate(items, start=1):
        print(f"{i}. {code} | {name} | {format_price(price)}")
    print(f"Có {len(items)} sản phẩm")


def print_main_menu():
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def print_filter_menu():
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")


def read_price(prompt):
    raw = input(prompt)
    value = check_price(raw)
    if value is None:
        print("Lỗi: Giá phải là số nguyên từ 0 đến 200000000")
        return None
    return value


def handle_filter(catalog):
    while True:
        print_filter_menu()
        choice = input("Chọn cách lọc (1-4): ").strip()
        match choice:
            case "1":
                low = read_price("Giá từ: ")
                if low is None:
                    continue
                high = read_price("Giá đến: ")
                if high is None:
                    continue
                try:
                    print_catalog(filter_in_range(catalog, low, high))
                except ValueError as err:
                    print(f"Lỗi: {err}")
            case "2":
                limit = read_price("Dưới mức giá: ")
                if limit is None:
                    continue
                print_catalog(filter_below(catalog, limit))
            case "3":
                minimum = read_price("Từ mức giá: ")
                if minimum is None:
                    continue
                print_catalog(filter_from(catalog, minimum))
            case "4":
                return
            case _:
                print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")


def handle_suggest(catalog):
    budget = read_price("Ngân sách: ")
    if budget is None:
        return
    best_fit, cheapest_over = suggest_by_budget(catalog, budget)
    if best_fit is None:
        print("Vừa túi tiền nhất: không có")
    else:
        print(f"Vừa túi tiền nhất: {best_fit[1]} | {best_fit[2]} | {format_price(best_fit[0])}")
    if cheapest_over is None:
        print("Rẻ nhất vượt ngân sách: không có")
    else:
        print(f"Rẻ nhất vượt ngân sách: {cheapest_over[1]} | {cheapest_over[2]} | {format_price(cheapest_over[0])}")


def handle_add(catalog):
    price = read_price("Giá sản phẩm: ")
    if price is None:
        return
    code_input = input("Mã sản phẩm (NKxxxx): ")
    ok, code_or_err = validate_code(code_input, catalog)
    if not ok:
        print(f"Lỗi: {code_or_err}")
        return
    name_input = input("Tên sản phẩm: ")
    ok, name_or_err = validate_name(name_input)
    if not ok:
        print(f"Lỗi: {name_or_err}")
        return
    pos = add_product(catalog, price, code_or_err, name_or_err)
    print(f"Đã thêm {code_or_err} ở vị trí {pos}")


def main():
    catalog = make_catalog()
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print_catalog(catalog)
            case "2":
                handle_filter(catalog)
            case "3":
                handle_suggest(catalog)
            case "4":
                handle_add(catalog)
            case "5":
                print("Tạm biệt!")
                break
            case _:
                print("Lỗi: Lựa chọn phải từ 1 đến 5")


if __name__ == "__main__":
    main()
