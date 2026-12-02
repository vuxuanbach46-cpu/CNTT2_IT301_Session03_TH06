"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""

import sys
import timeit

OPENING = 2000000  # tiền quỹ đầu ca
SAMPLE_BOOK = [
    ["GD001", "THU", 450000],
    ["GD002", "CHI", 120000],
    ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000],
    ["GD005", "THU", 215000],
    ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [
        [f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500]
        for k in range(n)
    ]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Số dư cuối = OPENING + tổng THU - tổng CHI."""
    balance_amount = OPENING
    for i in book:
        if i[1] == "THU":
            balance_amount += i[2]
        else:
            balance_amount -= i[2]
    return balance_amount


def running_balances(book):
    """List số dư ngay sau từng giao dịch, theo thứ tự sổ. Phải làm trong một lượt duyệt (O(n)),
    không tính lại từ đầu cho mỗi dòng."""
    current_balance = OPENING
    results = []

    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]

        results.append(current_balance)

    return results


def next_code(book):
    """Mã giao dịch tiếp theo: "GD" + số thứ tự (ít nhất 3 chữ số), số thứ tự = số giao dịch hiện có + 1."""
    next_number = len(book) + 1
    return f"GD{next_number:03d}"


def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    kind = kind_text.strip().upper()

    # Kiểm tra loại giao dịch.
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    # Chuyển số tiền sang số nguyên.
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    # Kiểm tra số tiền phải là số nguyên dương.
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    # Tính số dư hiện tại trước khi ghi giao dịch.
    current_balance = balance(book)

    # Không cho phép chi vượt số tiền hiện có.
    if kind == "CHI" and amount > current_balance:
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current_balance)}")

    # Tạo giao dịch mới và thêm vào cuối sổ.
    new_tx = [next_code(book), kind, amount]
    book.append(new_tx)

    return new_tx


def totals(book):
    """(tổng THU, tổng CHI, số dư cuối)."""
    total_income = 0
    total_expense = 0

    for tx in book:
        if tx[1] == "THU":
            total_income += tx[2]
        else:
            total_expense += tx[2]

    final_balance = OPENING + total_income - total_expense

    return total_income, total_expense, final_balance


def top_expenses(book, k):
    """k khoản CHI lớn nhất, lớn trước; bằng nhau giữ thứ tự trong sổ; không làm đổi book."""
    if type(k) is not int or k <= 0:
        raise ValueError("Số giao dịch phải là số nguyên dương")

    expenses = []

    # Lưu vị trí để giữ thứ tự ban đầu khi số tiền bằng nhau.
    for index, tx in enumerate(book):
        if tx[1] == "CHI":
            expenses.append((index, tx))

    # Sắp xếp theo số tiền giảm dần, sau đó theo vị trí tăng dần.
    expenses.sort(key=lambda item: (-item[1][2], item[0]))

    # Chỉ trả về các giao dịch, không trả về vị trí.
    return [tx for index, tx in expenses[:k]]


def benchmark(sizes, number=10):
    """Với từng n trong sizes, trên make_big_book(n): đo bằng timeit thời gian một lần balance (ms)
    và lấy sys.getsizeof của list sổ (byte). Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        book = make_big_book(n)

        # Đo thời gian trung bình của 1 lần tính số dư
        elapsed = timeit.timeit(lambda: balance(book), number=number)
        average_ms = (elapsed / number) * 1000

        # getsizeof chỉ đo kích thước của list ngoài.
        # Hàm để lấy kích thước bộ nhớ của một đối tượng python
        book_size = sys.getsizeof(book)

        results.append((n, average_ms, book_size))

    return results
