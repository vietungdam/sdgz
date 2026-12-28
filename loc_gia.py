from bisect import bisect_left

MIN_PRICE = 0
MAX_PRICE = 200_000_000


def make_catalog():
    return [
        (2_490_000, "NK1007", "Nồi chiên không dầu"),
        (3_990_000, "NK1002", "Máy lọc không khí"),
        (3_990_000, "NK1005", "Lò vi sóng"),
        (6_490_000, "NK1001", "Máy giặt 8kg"),
        (8_990_000, "NK1004", "Tủ lạnh 300L"),
        (8_990_000, "NK1008", "Điều hòa 1HP"),
        (12_990_000, "NK1003", "Tivi 55 inch"),
        (24_990_000, "NK1006", "Laptop văn phòng"),
    ]


def format_price(price):
    return f"{price:,}".replace(",", ".") + "đ"


def check_price(text):
    cleaned = text.strip().replace(".", "").replace(",", "")
    if not cleaned.isdigit():
        return None
    value = int(cleaned)
    if MIN_PRICE <= value <= MAX_PRICE:
        return value
    return None


def filter_in_range(catalog, low, high):
    if low > high:
        raise ValueError(f"Khoảng giá không hợp lệ: {format_price(low)} - {format_price(high)}")
    start = bisect_left(catalog, (low,))
    end = bisect_left(catalog, (high + 1,))
    return catalog[start:end]


def filter_below(catalog, limit):
    end = bisect_left(catalog, (limit,))
    return catalog[:end]


def filter_from(catalog, minimum):
    start = bisect_left(catalog, (minimum,))
    return catalog[start:]


def suggest_by_budget(catalog, budget):
    if not catalog:
        return None, None
    idx = bisect_left(catalog, (budget + 1,))
    best_fit = catalog[idx - 1] if idx > 0 else None
    cheapest_over = catalog[idx] if idx < len(catalog) else None
    return best_fit, cheapest_over


def validate_code(code, catalog):
    code = code.strip().upper()
    if len(code) != 6 or not code.startswith("NK") or not code[2:].isdigit():
        return False, "Mã sản phẩm phải có dạng NK và 4 chữ số"
    for item in catalog:
        if item[1] == code:
            return False, f"Mã sản phẩm đã có: {code}"
    return True, code


def validate_name(name):
    name = name.strip()
    if not (1 <= len(name) <= 40):
        return False, "Tên sản phẩm phải có từ 1 đến 40 ký tự"
    return True, name


def add_product(catalog, price, code, name):
    new_item = (price, code, name)
    idx = bisect_left(catalog, new_item)
    catalog.insert(idx, new_item)
    return idx + 1
