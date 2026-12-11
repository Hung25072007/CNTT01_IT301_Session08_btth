
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    board = NoticeBoard()

    for nid in reversed(ids):
        board.head = Node(nid, board.head)

        if board.tail is None:
            board.tail = board.head

    board.size = len(ids)
    return board


# 4 test AI viết sẵn

def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


# Test phản biện do em viết

def test_em_remove_all_consecutive():
    board = chain(["TB1", "TB2", "TB2", "TB2", "TB3"])

    assert remove_all(board, "TB2") == 3
    assert board.to_text() == "TB1 -> TB3 -> None"
    assert board.size == 2
    assert board.tail.value == "TB3"
    assert board.tail.next is None


def test_em_remove_all_tail():
    board = chain(["TB1", "TB2", "TB3"])

    assert remove_all(board, "TB3") == 1
    assert board.to_text() == "TB1 -> TB2 -> None"
    assert board.size == 2
    assert board.tail.value == "TB2"
    assert board.tail.next is None


def test_em_remove_all_everything():
    board = chain(["TB1", "TB1", "TB1"])

    assert remove_all(board, "TB1") == 3
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_remove_all_empty():
    board = chain([])

    assert remove_all(board, "TB1") == 0
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_count_all_matching():
    board = chain(["KT1", "KT2", "KT3"])

    assert count_with_prefix(board, "KT") == 3
    assert board.size == 3
    assert board.tail.value == "KT3"


def test_em_count_no_matching():
    board = chain(["TB1", "TB2"])

    assert count_with_prefix(board, "KT") == 0


def test_em_oldest_empty():
    board = chain([])

    assert oldest(board) is None


def test_em_oldest_one_notice():
    board = chain(["TB1"])

    assert oldest(board) == "TB1"
    assert board.head is board.tail
