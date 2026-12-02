"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""

from so_quy import (
    make_book,
    money,
    balance,
    running_balances,
    add_tx,
    totals,
    top_expenses,
    benchmark,
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        # Tính số dư sau mỗi giao dịch trong một lượt duyệt.
        balances = running_balances(book)

        for tx, current_balance in zip(book, balances):
            print(f"{format_tx(tx)} | số dư {money(current_balance)}")

    elif choice == "2":
        amount_text = input("Số giao dịch: ")

        try:
            k = int(amount_text.strip())

            if k <= 0:
                raise ValueError

        except (ValueError, AttributeError):
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return

        # Lấy k giao dịch cuối và đảo ngược để giao dịch mới nhất đứng trước.
        recent_transactions = book[-k:][::-1]

        for tx in recent_transactions:
            print(format_tx(tx))

    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")

    try:
        new_tx = add_tx(book, kind_text, amount_text)

        # Tính số dư sau khi giao dịch mới được thêm vào sổ.
        current_balance = balance(book)

        print(f"Đã ghi {new_tx[0]}. Số dư: {money(current_balance)}")

    except ValueError as error:
        print(f"Lỗi: {error}")


def report_menu(book):
    print("1. Tổng thu, tổng chi, số dư")
    print("2. Top 3 khoản chi lớn nhất")

    choice = input("Chọn báo cáo: ").strip()

    if choice == "1":
        total_income, total_expense, final_balance = totals(book)

        # In ba thông tin trên cùng một dòng theo yêu cầu kiểm tra.
        print(
            f"Tổng thu: {money(total_income)} | "
            f"Tổng chi: {money(total_expense)} | "
            f"Số dư: {money(final_balance)}"
        )

    elif choice == "2":
        expenses = top_expenses(book, 3)

        if not expenses:
            print("Chưa có khoản chi nào.")
            return

        # enumerate() tạo số thứ tự bắt đầu từ 1.
        for index, tx in enumerate(expenses, start=1):
            print(f"{index}. {format_tx(tx)}")

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    results = benchmark(SIZES)

    print("n | tính số dư (ms) | getsizeof list sổ (byte)")

    previous_time = None

    for n, elapsed_ms, book_size in results:
        if previous_time is None:
            time_text = f"{elapsed_ms:.2f}"
        else:
            ratio = elapsed_ms / previous_time
            time_text = f"{elapsed_ms:.2f} (x{ratio:.1f})"

        print(f"{n} | {time_text} | {book_size}")

        previous_time = elapsed_ms


def main():
    book = make_book()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(book)

        elif choice == "2":
            add_menu(book)

        elif choice == "3":
            report_menu(book)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            final_balance = balance(book)

            print(f"Chốt ca với số dư {money(final_balance)}. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
