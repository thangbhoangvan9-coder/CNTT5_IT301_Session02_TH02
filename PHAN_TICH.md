# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho sách | books (list[list]) | Danh sách có số thứ tự, mỗi dòng: `i. mã | tên | tồn <n> | giá`; dòng cuối: `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` | `Kho sách đang trống.` (khi rỗng) |
| 2. Nhập sách | code, (nếu mới: title, price_text, qty_text) (str từ input) | Mã đã có: `Mã đã có: <tên> (tồn <n>).` → `Đã cộng thêm sách. Tồn mới: <m>.` / Mã mới: `Đã thêm sách mới <MÃ>. Kho có <k> đầu sách.` | `Lỗi: Số lượng phải là số nguyên dương` / `Lỗi: Tên sách không được để trống` / `Lỗi: Giá bán phải là số nguyên dương` / `Lỗi: Mã sách không được để trống` / `Lỗi: Mã sách <MÃ> đã có trong kho` |
| 3. Bán sách | code, qty_text (str từ input) | `Đã bán. <tên> còn <n> cuốn.` | `Lỗi: Mã sách <MÃ> không có trong kho` / `Lỗi: Số lượng phải là số nguyên dương` / `Lỗi: Không đủ sách: còn <n> cuốn` |
| 4. Top 3 tồn nhiều | books (list) | `Top 3 sách tồn nhiều nhất:` + các dòng `i. mã | tên | tồn <n> | giá` | `Kho sách đang trống.` (khi rỗng) |
| Menu | lựa chọn (str từ input) | Gọi chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (khi nhập sai/Enter/abc/7/2.5) |

## 2. Luồng chương trình

```
MAIN:
1. books = make_books()  # lấy bản sao kho sách mẫu
2. Lặp vô hạn:
   a. show_menu()
   b. print "Chọn chức năng (1-5):"
   c. choice = input().strip()
   d. Nếu choice == "1": show_books(books)
      Nếu choice == "2": receive_menu(books)
      Nếu choice == "3": sell_menu(books)
      Nếu choice == "4": top_menu(books)
      Nếu choice == "5": in "Đã đóng sổ kho. Hẹn gặp lại!"; break
      Ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."

SHOW_BOOKS(books):
1. Nếu books rỗng: in "Kho sách đang trống."; return
2. Với i từ 1 đến len(books): in f"{i}. {format_book(books[i-1])}"
3. num, qty, value = stock_summary(books)
4. In f"Tổng: {num} đầu sách, {qty} cuốn, trị giá {money(value)}"

RECEIVE_MENU(books):
1. Hỏi "Mã sách:" → code
2. book = find_book(books, code)
3. Nếu book (mã đã có):
   a. In f"Mã đã có: {book[1]} (tồn {book[2]})."
   b. Hỏi "Số lượng nhập thêm:" → qty_text
   c. Gọi add_stock(book, qty_text) → new_qty
   d. In f"Đã cộng thêm sách. Tồn mới: {new_qty}."
4. Ngược lại (mã mới):
   a. Hỏi lần lượt: "Tên sách:", "Giá bán (đồng):", "Số lượng nhập:"
   b. Gọi add_book(books, code, title, price_text, qty_text) → new_book
   c. In f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách."
5. Bắt ValueError → in "Lỗi: {e}"

SELL_MENU(books):
1. Hỏi "Mã sách:" → code, "Số lượng bán:" → qty_text
2. Gọi sell_book(books, code, qty_text) → book
3. In f"Đã bán. {book[1]} còn {book[2]} cuốn."
4. Bắt ValueError → in "Lỗi: {e}"

TOP_MENU(books):
1. Nếu books rỗng: in "Kho sách đang trống."; return
2. In "Top 3 sách tồn nhiều nhất:"
3. top = top_stock(books, 3)
4. Với i từ 1 đến len(top): in f"{i}. {format_book(top[i-1])}"
```

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

**Tại sao không được sắp xếp thẳng trên danh sách kho:**
- Yêu cầu: "Thứ tự của kho không được thay đổi sau khi xem top"
- Lý do: Kho sách có thứ tự nhập/quản lý riêng (theo mã, theo nhà phát hành, v.v.). Sắp xếp lại sẽ làm mất thứ tự nghiệp vụ gốc, gây khó khăn khi đối soát, nhập xuất thực tế.

**Cách làm:** Tạo list phụ chứa tuple `(index_gốc, book)` rồi sắp xếp list phụ này.
- `indexed_books = list(enumerate(books))` → list `(i, book)` 
- Sắp xếp: `key=lambda x: (-x[1][2], x[0])` (giảm dần tồn, tăng dần index gốc)
- Lấy `k` phần tử đầu: `[book for _, book in indexed_books[:k]]`

**Bộ nhớ phụ theo n (số đầu sách):**
- `indexed_books`: n tuple `(int, list)` → **O(n)** bộ nhớ phụ
- List kết quả top k: k tham chiếu đến book gốc → **O(k)** ≈ O(1) vì k=3 cố định
- Tổng cộng: **O(n)** bộ nhớ phụ

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho + tổng | O(n) | Duyệt 1 lần in n sách + tính tổng O(n) |
| 2. Nhập sách | O(n) | find_book O(n) + add_stock O(1) hoặc add_book O(n) kiểm tra trùng mã |
| 3. Bán sách | O(n) | find_book O(n) + cập nhật O(1) |
| 4. Top 3 tồn nhiều | O(n log n) | enumerate O(n) + sort O(n log n) + slice O(k) |

**Lưu ý:** Với n nhỏ (vài trăm đầu sách) O(n log n) hoàn toàn chấp nhận được. Nếu cần tối ưu hơn có thể dùng heap O(n log k) nhưng chưa học trong khóa.
