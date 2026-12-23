# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

List ban đầu: `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (9 phần tử, chỉ số `0..8`).

| Lượt (`i`) | `min_index` | List sau lượt |
|---|---|---|
| Ban đầu | — | `[259, 99, 149, 389, 129, 99, 459, 75, 199]` |
| Lượt 1 (`i = 0`) | `7` (`75`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` *(đổi `[0] ↔ [7]`)* |
| Lượt 2 (`i = 1`) | `1` (`99`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` *(đổi `[1] ↔ [1]`, không đổi)* |
| Lượt 3 (`i = 2`) | `5` (`99`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` *(đổi `[2] ↔ [5]`)* |

**Vì sao kết quả `[75, 99, 99]` đúng mà trang shop vẫn bị lỗi?**
- `prices[:3]` cắt đúng 3 phần tử nhỏ nhất `[75, 99, 99]`.
- Tuy nhiên, hàm đã thực hiện hoán đổi trực tiếp trên **chính đối tượng list `prices` gốc** (`75` nhảy lên đầu, `259` bị đẩy xuống vị trí `7`, `149` bị đẩy xuống vị trí `5`), nên trang shop dùng chung list `prices` đó bị xáo trộn thứ tự đăng bán ban đầu.

## 2. Lỗi đổi list gốc

- **Dòng gây lỗi:** dòng 9 của mã cũ:
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
  thao tác trực tiếp lên tham số `prices` (truyền theo tham chiếu).
- **Cách sửa:** Tạo bản sao `work = prices[:]` ngay đầu hàm rồi chạy đúng giải thuật Selection sort $k$ lượt trên `work` và trả về `work[:limit]`. Khi đó `prices` gốc hoàn toàn không bị thay đổi.

## 3. Lỗi với k âm

- Với `k = -2`:
  - `range(-2)` là dãy rỗng nên vòng `for i in range(k):` chạy **0 lượt**.
  - Tuy nhiên dòng `return prices[:k]` trở thành `return prices[:-2]` — trong Python, lát cắt có chỉ số kết thúc âm `-2` nghĩa là **lấy từ đầu đến trước 2 phần tử cuối** (trên list 9 phần tử, trả về tới **7 phần tử**: `[75, 99, 99, 389, 129, 149, 459]`), chứ không phải list rỗng!
- **Vì sao `k = 0` lại tình cờ đúng?** Với `k = 0`, `range(0)` chạy 0 lượt và `prices[:0]` cắt từ chỉ số `0` đến `0` nên trả về `[]`.
- **Cách sửa:** Kiểm tra `if k <= 0 or not prices: return []` ngay đầu hàm.

## 4. Lỗi khi k lớn hơn số món

Với list 4 món `[120, 80, 95, 60]` (`len(prices) == 4`, chỉ số hợp lệ `0..3`) và `k = 10`:
- Các lượt `i = 0, 1, 2, 3` chạy qua hết 4 phần tử hợp lệ.
- Sang **lượt thứ 5 (`i = 4`)**:
  - `min_index = 4`.
  - Vòng trong `for j in range(5, 4):` không chạy lượt nào.
  - Tại **dòng 9** (`prices[i], prices[min_index] = prices[min_index], prices[i]`), Python truy cập `prices[4]` vượt quá chỉ số lớn nhất (`3`) nên ném lỗi **`IndexError: list index out of range`**.
- **Cách sửa:** Giới hạn `limit = min(k, len(work))` và chỉ chạy `passes = min(limit, len(work) - 1)` lượt.

## 5. Số phép so sánh của k lượt

Với list có $n$ món và chạy $k$ lượt Selection sort ($1 \le k < n$), lượt `i` ($i = 0, \dots, k - 1$) so sánh $n - 1 - i$ lần:

$$\text{Số phép so sánh} = (n - 1) + (n - 2) + \dots + (n - k) = k \cdot n - \frac{k(k + 1)}{2} = \frac{k(2n - k - 1)}{2}$$

*(Nếu $k \ge n$, chạy tối đa $n - 1$ lượt, tốn đúng $\frac{n(n - 1)}{2}$ phép so sánh.)*

**Tính cho $n = 2.000$, $k = 5$:**
- **Chạy 5 lượt Selection sort:**
  $$1999 + 1998 + 1997 + 1996 + 1995 = \mathbf{9.985} \text{ phép so sánh.}$$
- **Xếp cả list bằng Selection sort ($n - 1 = 1999$ lượt):**
  $$\frac{2000 \times 1999}{2} = \mathbf{1.999.000} \text{ phép so sánh.}$$
- **So sánh:** Chạy 5 lượt tốn ít hơn khoảng **200 lần** so với xếp cả list!

## 6. Khi nào chạy k lượt

- **Nên chạy $k$ lượt Selection sort** khi **$k \ll n$** (rất nhỏ so với $n$, ví dụ lấy top 3–6 món rẻ nhất trong shop 2.000 món): chi phí là $O(k \cdot n) \approx O(n)$ thay vì $O(n^2)$ của Selection sort toàn bộ (thậm chí còn ít hơn $O(n \log n)$ khi $k < \log_2 n$).
- **Khi nào hai cách tốn như nhau (hoặc gần như nhau)?**
  - Khi **$k \ge n - 1$** (ví dụ $k = n - 1$ hoặc $k \ge n$), số lượt `passes = min(limit, n - 1)` đúng bằng $n - 1$ lượt, nên **tốn đúng bằng nhau** ($\frac{n(n-1)}{2}$ phép so sánh).
  - Khi $k$ cỡ một phần đáng kể của $n$ (như $k = n / 2$), chạy $k$ lượt tốn $\approx \frac{3}{8} n^2 = O(n^2)$ — cùng bậc với xếp cả list bằng Selection sort và chậm hơn nhiều so với dùng thuật toán $O(n \log n)$ (như Merge sort / Timsort).

## 7. Bộ nhớ phụ

- **Bộ nhớ phụ sau khi sửa:** **$O(n)$** do tạo bản sao `work = prices[:]` gồm $n$ phần tử (cộng thêm lát cắt trả về `work[:limit]` tối đa $k \le n$ phần tử).
- **Ý tưởng giữ list gốc mà không chép cả list ($O(k)$ bộ nhớ phụ):**
  - *Cách 1 (mảng/heap kích thước $k$):* Duyệt `prices` một lần, duy trì một vùng nhớ nhỏ (list sắp sẵn hoặc max-heap) chỉ giữ đúng $k$ giá nhỏ nhất đã gặp (bộ nhớ phụ $O(k)$ thay vì $O(n)$).
  - *Cách 2 (lưu tập chỉ số đã chọn):* Chỉ lưu tập/list các **chỉ số đã chọn** `picked` kích thước tối đa $k$; ở mỗi lượt trong $k$ lượt, quét `prices` tìm phần tử nhỏ nhất có chỉ số chưa nằm trong `picked` rồi ghi giá đó vào kết quả (không sửa và không chép `prices`, chỉ tốn $O(k)$ bộ nhớ phụ).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| **List rỗng:** `cheapest_k([], 3)` | `[]` | Đạt (`[]`) |
| **`k = 0`:** `cheapest_k([259, 99, 149], 0)` | `[]`, list gốc giữ nguyên | Đạt (`[]`, gốc giữ nguyên) |
| **`k` âm:** `cheapest_k([259, 99, 149], -2)` | `[]`, list gốc giữ nguyên | Đạt (`[]`, gốc giữ nguyên) |
| **`k` lớn hơn số món:** `cheapest_k([120, 80, 95, 60], 10)` | `[60, 80, 95, 120]`, list gốc giữ nguyên | Đạt (`[60, 80, 95, 120]`) |
| **Giá trùng nhau:** `cheapest_k([259, 99, 149, 389, 129, 99, 459, 75, 199], 3)` | `[75, 99, 99]`, list gốc giữ nguyên `[259, 99, ..., 199]` | Đạt (`[75, 99, 99]`, gốc giữ nguyên) |
