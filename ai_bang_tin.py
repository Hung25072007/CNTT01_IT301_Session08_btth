
"""Ba hàm tiện ích cho bảng tin."""
from bang_tin import NoticeBoard


def remove_all(board, notice_id):
    """Xóa tất cả thông báo có mã notice_id."""
    removed = 0

    while board.head is not None and board.head.value == notice_id:
        board.head = board.head.next
        board.size -= 1
        removed += 1

    if board.head is None:
        board.tail = None
        return removed

    prev = board.head
    current = board.head.next

    while current is not None:
        if current.value == notice_id:
            prev.next = current.next
            board.size -= 1
            removed += 1

            if current is board.tail:
                board.tail = prev

            current = prev.next
        else:
            prev = current
            current = current.next

    return removed


def count_with_prefix(board, prefix):
    """Đếm thông báo bắt đầu bằng prefix."""
    total = 0
    current = board.head

    while current is not None:
        if current.value.startswith(prefix):
            total += 1

        current = current.next

    return total


def oldest(board):
    """Trả về thông báo cũ nhất."""
    if board.tail is None:
        return None

    return board.tail.value


if __name__ == "__main__":
    print(NoticeBoard().to_text())
