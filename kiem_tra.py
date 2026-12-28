import subprocess
import sys
import time

from loc_gia import (
    add_product,
    filter_below,
    filter_from,
    filter_in_range,
    make_catalog,
    suggest_by_budget,
)


def test_1_filter_boundaries():
    catalog = make_catalog()
    r = filter_in_range(catalog, 3_990_000, 8_990_000)
    assert len(r) == 5
    assert r[0][1] == "NK1002" and r[-1][1] == "NK1008"
    assert len(filter_in_range(catalog, 4_000_000, 5_000_000)) == 0
    assert len(filter_below(catalog, 3_990_000)) == 1
    assert len(filter_from(catalog, 8_990_000)) == 4
    try:
        filter_in_range(catalog, 9_000_000, 3_000_000)
        raise AssertionError("Phải ném ValueError khi low > high")
    except ValueError:
        pass
    print("[PASS] Mục 1: Lọc theo giá và hai đầu khoảng")


def test_2_suggest_and_add():
    catalog = make_catalog()
    assert suggest_by_budget([], 5_000_000) == (None, None)
    best, over = suggest_by_budget(catalog, 1_000_000)
    assert best is None and over[1] == "NK1007"
    best, over = suggest_by_budget(catalog, 30_000_000)
    assert best[1] == "NK1006" and over is None
    best, over = suggest_by_budget(catalog, 3_990_000)
    assert best[1] == "NK1005" and over[1] == "NK1001"
    pos = add_product(catalog, 3_990_000, "NK1009", "Ấm siêu tốc")
    assert pos == 4
    assert catalog[3][1] == "NK1009"
    print("[PASS] Mục 2: Gợi ý ngân sách và thêm sản phẩm đúng vị trí")


def test_3_performance():
    big_catalog = [(i * 1000, f"NK{i:04d}", f"SP {i}") for i in range(100_000)]
    start = time.perf_counter()
    res = filter_in_range(big_catalog, 20_000_000, 80_000_000)
    suggest_by_budget(big_catalog, 50_000_000)
    elapsed = time.perf_counter() - start
    assert len(res) == 60_001
    assert elapsed < 2.0
    print(f"[PASS] Mục 3: Hiệu năng 100.000 sản phẩm ({elapsed:.4f}s < 2.0s)")


def test_4_cli_integration():
    user_input = "\n".join([
        "1",
        "2", "1", "3.990.000", "8990000",
        "1", "9000000", "3000000",
        "9",
        "4",
        "3", "3990000",
        "4", "3.990.000", "NK1009", "Am sieu toc",
        "4", "abc",
        "4", "1000000", "AB1234",
        "4", "1000000", "NK1009",
        "4", "1000000", "NK1010", "",
        "5",
    ]) + "\n"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=user_input,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    out = proc.stdout
    assert proc.returncode == 0
    assert "Có 8 sản phẩm" in out
    assert "Có 5 sản phẩm" in out
    assert "Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ" in out
    assert "Lỗi: Lựa chọn lọc phải từ 1 đến 4" in out
    assert "Vừa túi tiền nhất: NK1005" in out
    assert "Đã thêm NK1009 ở vị trí 4" in out
    assert "Lỗi: Giá phải là số nguyên từ 0 đến 200000000" in out
    assert "Lỗi: Mã sản phẩm phải có dạng NK và 4 chữ số" in out
    assert "Lỗi: Mã sản phẩm đã có: NK1009" in out
    assert "Lỗi: Tên sản phẩm phải có từ 1 đến 40 ký tự" in out
    print("[PASS] Mục 4: Chạy thử CLI main.py đầy đủ các thông báo")


if __name__ == "__main__":
    test_1_filter_boundaries()
    test_2_suggest_and_add()
    test_3_performance()
    test_4_cli_integration()
