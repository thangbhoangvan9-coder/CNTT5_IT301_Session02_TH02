"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import make_books, money, format_book, stock_summary, find_book, add_stock, add_book, sell_book, top_stock


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""
    if not books:
        print("Kho sách đang trống.")
        return
    
    for i, book in enumerate(books, 1):
        print(f"{i}. {format_book(book)}")
    
    num_titles, total_qty, total_value = stock_summary(books)
    print(f"Tổng: {num_titles} đầu sách, {total_qty} cuốn, trị giá {money(total_value)}")


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""
    print("Mã sách:")
    code = input()
    
    book = find_book(books, code)
    if book:
        # Mã đã có
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")
        print("Số lượng nhập thêm:")
        qty_text = input()
        try:
            new_qty = add_stock(book, qty_text)
            print(f"Đã cộng thêm sách. Tồn mới: {new_qty}.")
        except ValueError as e:
            print(f"Lỗi: {e}")
    else:
        # Mã mới
        print("Tên sách:")
        title = input()
        print("Giá bán (đồng):")
        price_text = input()
        print("Số lượng nhập:")
        qty_text = input()
        
        try:
            new_book = add_book(books, code, title, price_text, qty_text)
            print(f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách.")
        except ValueError as e:
            print(f"Lỗi: {e}")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""
    print("Mã sách:")
    code = input()
    print("Số lượng bán:")
    qty_text = input()
    
    try:
        book = sell_book(books, code, qty_text)
        print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""
    if not books:
        print("Kho sách đang trống.")
        return
    
    print("Top 3 sách tồn nhiều nhất:")
    top = top_stock(books, 3)
    for i, book in enumerate(top, 1):
        print(f"{i}. {format_book(book)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    books = make_books()
    
    while True:
        show_menu()
        print("Chọn chức năng (1-5):")
        choice = input().strip()
        
        if choice == "1":
            show_books(books)
        elif choice == "2":
            receive_menu(books)
        elif choice == "3":
            sell_menu(books)
        elif choice == "4":
            top_menu(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
