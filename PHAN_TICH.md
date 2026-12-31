# Phân tích và thiết kế: xếp hạng tài xế Lalamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng xếp hạng | Không có | `Hạng <h> \| <mã> \| <c> chuyến` (xếp theo hạng, cùng hạng theo mã) và `Có <n> tài xế` | Rỗng: `Có 0 tài xế` |
| 2. Thêm tài xế | `code` (`str`), `count_text` (`str`) | `Đã thêm <mã>: <c> chuyến` | Sai mã: `Lỗi: Mã tài xế phải có dạng LA và 3 chữ số`; trùng mã: `Lỗi: Mã tài xế đã có: <mã>`; sai số chuyến: `Lỗi: Số chuyến phải là số nguyên từ 0 đến 2000` |
| 3. Đối chiếu | `seed` (0..9999), `rounds` (1..5000) | `Hạt giống <s>: bản mới khớp bản cũ ở cả <r> bộ` hoặc `lệch <k>/<r> bộ, bộ lệch đầu tiên <list>` | Sai hạt giống/số bộ: `Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999` / `Số bộ...` |
| 4. Đo bản cũ và bản mới | Không có | Bảng `n \| bản cũ (ms) \| bản mới (ms)` cho `n = 500, 1000, 2000` | Không có |
| 5. Thoát | Không có | `Tạm biệt!` và thoát | Nhập ngoài 1..5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `drivers = make_drivers()`, `codes = {c for c, _ in drivers}`.
2. Lặp vô hạn: in menu (`show_menu()`), đọc `choice`.
3. Rẽ nhánh theo `choice` (`"1"`..`"5"`), bọc trong `try ... except ValueError as err:` để in `Lỗi: {err}` mà không dừng chương trình.
4. Nếu `choice == "5"`, in `Tạm biệt!` và `break`.

## 3. Số phép so sánh của bản cũ

Với $n$ tài xế, `slow_ranks` dùng hai vòng lặp lồng nhau duyệt qua mọi cặp `(mine, other)`, nên luôn thực hiện đúng $n^2$ phép so sánh ($O(n^2)$).

## 4. Thiết kế bản mới và Big-O

- **Ý tưởng `fast_ranks(counts)`:**
  1. Sắp xếp một bản sao giảm dần: `desc = sorted(counts, reverse=True)` ($O(n \log n)$).
  2. Duyệt `desc` từ trái sang phải (chỉ số `pos` từ `1`): phần tử đầu tiên có giá trị `val` chính là người đứng đầu nhóm đồng hạng, nên số tài xế có số chuyến lớn hơn `val` đúng bằng `pos - 1`, tức hạng của `val` là `pos`. Lưu `rank_of[val] = pos` nếu `val` chưa có trong từ điển `rank_of` ($O(n)$).
  3. Trả về `[rank_of[c] for c in counts]` để giữ nguyên thứ tự đầu vào ($O(n)$).
- **Big-O:** Thời gian $O(n \log n)$, bộ nhớ phụ $O(n)$.

## 5. Bằng chứng cùng kết quả

| Hạt giống | Số bộ | Kết quả |
|---|---|---|
| 7 | 300 | Bản mới khớp bản cũ ở cả 300 bộ |
| 24 | 500 | Bản mới khớp bản cũ ở cả 500 bộ |
| 99 | 1000 | Bản mới khớp bản cũ ở cả 1000 bộ |

## 6. Số đo bản cũ và bản mới

Phiên bản Python, máy đo: Python 3.14.6, Apple M3 Pro, macOS 26.7.3.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 2.4 | 0.05 |
| 1000 | 11.0 | 0.10 |
| 2000 | 47.2 | 0.19 |

- **Tỉ lệ khi `n` gấp đôi:** Bản cũ tăng khoảng **4.3–4.6 lần** ($O(n^2)$: `2.4 -> 11.0 -> 47.2 ms`), còn bản mới tăng khoảng **1.9–2.0 lần** ($O(n \log n)$: `0.05 -> 0.10 -> 0.19 ms`).

## 7. Nghiên cứu mở rộng: cProfile (nguồn đã đọc)

- **Kết quả chạy `nghien_cuu.py` với `n = 3.000`:**
  - `slow_ranks`: `3002` lời gọi hàm trong `0.118 s`; hàm tốn thời gian nhất là `slow_ranks` (`0.118 s` `tottime`), `list.append` được gọi `3000` lần.
  - `fast_ranks`: `3` lời gọi hàm trong `0.001 s`; hàm tốn thời gian nhất là `fast_ranks` và `builtins.sorted` (`0.001 s` `cumtime`).
- **`cProfile` trả lời được câu hỏi nào mà `timeit` không trả lời được?** `timeit` chỉ cho biết tổng thời gian chạy của cả hàm, còn `cProfile` cho biết **bên trong hàm gọi những hàm con nào, mỗi hàm được gọi bao nhiêu lần (`ncalls`) và hàm nào chiếm nhiều thời gian nhất (`tottime` / `cumtime`)** để tìm đúng nút thắt cổ chai.
- **Nguồn đã đọc:** Python Standard Library Documentation — *The Python Profilers* (`cProfile`, `pstats`): https://docs.python.org/3/library/profile.html
