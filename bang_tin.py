
"""Bảng tin thông báo khóa học Rikkei Learn."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class NoticeBoard:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])


def post(board, notice_id):
    """Đăng thông báo mới lên đầu bảng tin O(1)."""
    new_node = Node(notice_id)

    if board.head is None:
        board.head = new_node
        board.tail = new_node
    else:
        new_node.next = board.head
        board.head = new_node

    board.size += 1


def latest(board, k):
    """Lấy tối đa k thông báo mới nhất."""
    result = []
    current = board.head
    count = 0

    while current is not None and count < k:
        result.append(current.value)
        current = current.next
        count += 1

    return result


def pin(board, notice_id):
    """Đưa thông báo được chọn lên đầu bảng tin."""
    if board.head is None:
        return False

    if board.head.value == notice_id:
        return True

    prev = board.head
    current = board.head.next

    while current is not None:
        if current.value == notice_id:
            prev.next = current.next

            if current is board.tail:
                board.tail = prev

            current.next = board.head
            board.head = current

            return True

        prev = current
        current = current.next

    return False


def archive_old(board, keep):
    """Giữ lại keep thông báo đầu, cắt các thông báo cũ."""
    removed = []

    if keep >= board.size:
        return removed

    if keep == 0:
        current = board.head

        while current is not None:
            removed.append(current.value)
            current = current.next

        board.head = None
        board.tail = None
        board.size = 0

        return removed

    current = board.head

    for i in range(keep - 1):
        current = current.next

    old = current.next
    current.next = None
    board.tail = current

    while old is not None:
        removed.append(old.value)
        old = old.next

    board.size = keep

    return removed


# Phần B: Big-O
ANSWERS = {
    "post": "O(1)",
    "pin_xau_nhat": "O(n)",
    "archive_old": "O(n)",
    "list_post_dau": "O(n)"
}


if __name__ == "__main__":
    board = NoticeBoard()

    for nid in ["TB101", "TB102", "TB103", "TB104", "TB105"]:
        post(board, nid)

    print(board.to_text(), "| size:", board.size)
    print("3 tin mới nhất:", latest(board, 3))
    print("Ghim TB101:", pin(board, "TB101"), "|", board.to_text())
    print("Lưu trữ:", archive_old(board, 2))
    print(board.to_text(), "| size:", board.size)
