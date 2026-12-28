# PHÂN TÍCH LỖI — BÀI 7: LỖI TỔNG ĐÀI TRA ĐƠN CỦA KHÁCH THIẾU ĐƠN VÀ BÁO INDEXERROR Ở GHN

Dữ liệu mẫu: `keys = ["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"]` (độ dài `7`, chỉ số từ `0` đến `6`).

---

## 1. Chạy tay `insert_position(keys, "KH03")` của mã hiện tại

| Vòng | `lo` | `hi` | `mid` | `keys[mid]` | `ket_qua` (trước) | So sánh & Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | `"KH03"` | 7 | `keys[3] == "KH03"` → **`return 3` ngay lập tức** |

- **Kết quả của mã hiện tại:** `3` (vị trí đơn cuối cùng của `KH03` là `GH10088`).
- **Kết quả đúng phải là:** `1` (vị trí đơn đầu tiên của `KH03` là `GH10047`).

---

## 2. Dòng nào làm khách `KH03` thiếu hai đơn? Lỗi trái bước nào? Vì sao `KH01` vẫn đúng?

- **Dòng lệnh gây lỗi:**
  ```python
  if keys[mid] == target:
      return mid
  ```
  và nhánh `if keys[mid] > target:` (đáng lẽ phải gộp chung thành `if keys[mid] >= target:`).
- **Trái với bước của giải thuật:** Trái với **Bước 3 (B3)** — khi `keys[mid] >= target` thì phải ghi `ket_qua = mid` rồi tiếp tục tìm bên trái (`hi = mid - 1`), **không được dừng khi bằng nhau**.
- **Vì sao tra `KH01` vẫn đúng?** Vì `KH01` chỉ có **đúng 1 đơn duy nhất** trong danh sách (`keys[0]`). Dù dừng ngay khi gặp bằng nhau thì chỉ số gặp được cũng chính là chỉ số đầu tiên (và duy nhất) của `KH01`.

---

## 3. Chạy tay `orders_of(orders, "KH07")` của mã hiện tại

`insert_position(keys, "KH07")` trả về `i = 5` (tình cờ gặp đúng `keys[5] == "KH07"` ở vòng 2).

Sau đó vòng `while keys[i] == customer:` chạy như sau:

| Vòng `while` | `i` | `keys[i]` | So sánh `keys[i] == "KH07"` | Hành động |
|---|---|---|---|---|
| 1 | 5 | `"KH07"` | Đúng | Thêm `"GH10160"`, tăng `i` lên `6` |
| 2 | 6 | `"KH07"` | Đúng | Thêm `"GH10194"`, tăng `i` lên `7` |
| 3 | 7 | **Lỗi!** | Không thực hiện được | **`IndexError: list index out of range`** (do chỉ số hợp lệ lớn nhất là `6`) |

---

## 4. Vì sao `IndexError` chỉ xảy ra với khách ở cuối list? Viết lại điều kiện `while` và giải thích thứ tự

- **Vì sao chỉ xảy ra với khách có đơn ở cuối list?**
  Với các khách không nằm ở cuối list (như `KH01`, `KH03`, `KH05`), sau đơn cuối cùng của họ luôn còn ít nhất một phần tử của khách khác (khác `customer`), nên điều kiện `keys[i] == customer` sẽ trả về `False` và dừng vòng lặp trước khi `i` chạm tới `len(keys)`. Riêng khách ở cuối list (`KH07`), `i` đi hết phần tử cuối cùng (`i = 6`) và tăng lên `i = 7 == len(keys)`, khiến lần đọc `keys[7]` vượt ngoài phạm vi list và gây `IndexError`.
- **Điều kiện `while` đúng:**
  ```python
  while i < len(keys) and keys[i] == customer:
  ```
- **Vì sao thứ tự hai vế quan trọng?**
  Python đánh giá biểu thức `and` theo cơ chế **ngắn mạch (short-circuit evaluation)** từ trái sang phải. Khi `i == len(keys)`, vế trái `i < len(keys)` trả về `False` nên Python dừng ngay, **không đánh giá vế phải `keys[i] == customer`**, tránh được `IndexError`. Nếu đảo ngược thứ tự (`keys[i] == customer and i < len(keys)`), Python vẫn cố đọc `keys[len(keys)]` trước và vẫn báo `IndexError`.

---

## 5. Chạy tay `insert_position(keys, "KH03")` của bản đã sửa

| Vòng | `lo` | `hi` | `mid` | `keys[mid]` | So sánh với `"KH03"` | `ket_qua` (sau) | Cập nhật |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | `"KH03"` | `"KH03" >= "KH03"` | `3` | `hi = 3 - 1 = 2` |
| 2 | 0 | 2 | 1 | `"KH03"` | `"KH03" >= "KH03"` | `1` | `hi = 1 - 1 = 0` |
| 3 | 0 | 0 | 0 | `"KH01"` | `"KH01" < "KH03"` | `1` | `lo = 0 + 1 = 1` |

Kết thúc vòng lặp vì `lo = 1 > hi = 0`. Hàm trả về `ket_qua = 1` (đúng vị trí đơn đầu tiên của `KH03`).

---

## 6. Độ phức tạp khi có $n$ đơn và khách có $k$ đơn

- Lấy `keys = [o[0] for o in orders]`: $O(n)$ (nếu chỉ tính riêng thuật toán tìm + gom thì là $O(\log n + k)$).
- Tìm vị trí chèn bằng `insert_position`: $O(\log n)$.
- Duyệt sang phải thu thập $k$ đơn của khách: $O(k)$.
- **So với duyệt cả list ($O(n)$):** Nếu `keys` đã có sẵn (hoặc tìm trực tiếp trên `orders`), tìm kiếm nhị phân tốn $O(\log n + k)$, nhanh hơn rất nhiều so với duyệt tuyến tính $O(n)$ khi $n$ lớn và $k$ nhỏ.

---

## 7. Đếm số đơn của khách bằng hai lần tìm kiếm nhị phân

Dùng hai lần tìm vị trí chèn (biến thể `lower_bound` và `upper_bound`):
- `left = insert_position(keys, customer)` — chỉ số nhỏ nhất $i$ thỏa `keys[i] >= customer` (vị trí đơn đầu tiên).
- `right = first_greater(keys, customer)` — chỉ số nhỏ nhất $j$ thỏa `keys[j] > customer` (vị trí ngay sau đơn cuối cùng).
- **Công thức số đơn:**
  $$\text{so\_don} = \text{right} - \text{left}$$
  Nếu khách không có đơn thì `left == right`, hiệu bằng `0`.

---

## 8. Năm bộ dữ liệu thử

| STT | Trường hợp | Dữ liệu đầu vào (`orders`, `customer`) | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|---|
| 1 | List rỗng | `[]`, `"KH01"` | `[]` | `[]` |
| 2 | Khách nhỏ hơn mọi mã | `[("KH01","GH10021"), ("KH03","GH10047")]`, `"KH00"` | `[]` | `[]` |
| 3 | Khách lớn hơn mọi mã | `[("KH01","GH10021"), ("KH03","GH10047")]`, `"KH99"` | `[]` | `[]` |
| 4 | Khách có nhiều đơn ở giữa | 7 đơn mẫu, `"KH03"` | `["GH10047", "GH10052", "GH10088"]` | `["GH10047", "GH10052", "GH10088"]` |
| 5 | Khách có nhiều đơn ở cuối | 7 đơn mẫu, `"KH07"` | `["GH10160", "GH10194"]` | `["GH10160", "GH10194"]` |
