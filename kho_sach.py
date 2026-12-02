"""Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn. Trả về bản sao kho sách mẫu."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Có sẵn. "FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ"."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai (rỗng, chữ, số thực, 0, âm) báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def stock_summary(books):
    """Trả về bộ (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn = tổng số cuốn × giá của từng đầu sách)."""
    num_titles = len(books)
    total_qty = sum(book[2] for book in books)
    total_value = sum(book[2] * book[3] for book in books)
    return num_titles, total_qty, total_value


def find_book(books, code):
    """Đầu sách có mã code (không phân biệt hoa thường, bỏ khoảng trắng hai đầu) hoặc None."""
    target = code.strip().upper()
    for book in books:
        if book[0] == target:
            return book
    return None


def add_stock(book, qty_text):
    """Cộng thêm số cuốn vào đầu sách đã có, trả về số tồn mới.
    Số lượng sai báo ValueError("Số lượng phải là số nguyên dương")."""
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += qty
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào cuối kho, trả về đầu sách mới. Lỗi (kho giữ nguyên):
    "Mã sách không được để trống", "Mã sách <MÃ> đã có trong kho", "Tên sách không được để trống",
    "Giá bán phải là số nguyên dương", "Số lượng phải là số nguyên dương"."""
    # Chuẩn hóa mã sách
    code_clean = code.strip().upper()
    
    # Kiểm tra mã trống
    if not code_clean:
        raise ValueError("Mã sách không được để trống")
    
    # Kiểm tra mã đã có
    for book in books:
        if book[0] == code_clean:
            raise ValueError(f"Mã sách {code_clean} đã có trong kho")
    
    # Kiểm tra tên trống
    title_clean = title.strip()
    if not title_clean:
        raise ValueError("Tên sách không được để trống")
    
    # Kiểm tra giá bán
    price = parse_positive(price_text, "Giá bán phải là số nguyên dương")
    
    # Kiểm tra số lượng
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    
    # Tạo đầu sách mới và thêm vào cuối
    new_book = [code_clean, title_clean, qty, price]
    books.append(new_book)
    return new_book


def sell_book(books, code, qty_text):
    """Bán qty cuốn, trả về đầu sách sau khi bán. Lỗi (kho giữ nguyên): "Mã sách <MÃ> không có trong kho",
    "Số lượng phải là số nguyên dương", "Không đủ sách: còn <n> cuốn"."""
    # Tìm sách
    target = code.strip().upper()
    book = None
    for b in books:
        if b[0] == target:
            book = b
            break
    
    if book is None:
        raise ValueError(f"Mã sách {target} không có trong kho")
    
    # Kiểm tra số lượng
    qty = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    
    # Kiểm tra đủ tồn
    if qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")
    
    # Bán sách
    book[2] -= qty
    return book


def top_stock(books, k):
    """List k đầu sách tồn nhiều nhất, nhiều trước; bằng nhau thì giữ thứ tự trong kho; không làm đổi thứ tự của books."""
    # Tạo list chứa (index, book) để giữ thứ tự gốc khi tồn bằng nhau
    indexed_books = list(enumerate(books))
    # Sắp xếp: tồn giảm dần (-book[2]), index tăng dần (i)
    indexed_books.sort(key=lambda x: (-x[1][2], x[0]))
    # Lấy k đầu sách đầu tiên
    result = [book for _, book in indexed_books[:k]]
    return result
