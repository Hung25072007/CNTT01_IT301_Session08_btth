
# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Nguyễn Việt Hưng
Mã sinh viên: B25DTCN098

## 1. Kết quả phản biện

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Cách sửa | Kết quả sau sửa |
|---|---|---|---|---|---|---|
| remove_all | Hai node trùng liên tiếp | test_em_remove_all_consecutive | Đỏ | Sửa | Không tăng prev khi xóa node, cập nhật tail | Xanh |
| remove_all | Xóa node cuối | test_em_remove_all_tail | Đỏ | Sửa | Cập nhật tail về node trước | Xanh |
| remove_all | Xóa tất cả node | test_em_remove_all_everything | Xanh | Sửa | Giữ cách xử lý head rỗng | Xanh |
| count_with_prefix | Tất cả phần tử cùng prefix | test_em_count_all_matching | Xanh | Giữ | Không cần sửa | Xanh |
| count_with_prefix | Không có phần tử phù hợp | test_em_count_no_matching | Xanh | Giữ | Không cần sửa | Xanh |
| oldest | Bảng tin rỗng | test_em_oldest_empty | Đỏ | Sửa | Kiểm tra tail None trước khi truy cập value | Xanh |
| oldest | Chỉ có một thông báo | test_em_oldest_one_notice | Xanh | Giữ cách làm | Giữ nguyên cách lấy tail.value | Xanh |

## 2. Kết quả kiểm thử

Lệnh chạy:

python -m pytest -q test_ai_bang_tin.py

Kết quả cuối cùng: 12 passed.

## 3. Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Vì 4 test ban đầu chưa kiểm tra đầy đủ các trường hợp biên.
Chúng chưa kiểm tra hai node trùng nhau liên tiếp, xóa node cuối và lấy thông báo cũ nhất khi bảng tin rỗng.

## 4. Câu lệnh đã gửi AI

- Câu lệnh:

Hãy kiểm tra ba hàm remove_all, count_with_prefix và oldest.
Tìm các trường hợp biên có thể gây lỗi, đề xuất test pytest
và cách sửa để đảm bảo head, tail, size luôn chính xác.

- Chỗ không đồng ý và bằng chứng:

Em không đồng ý với hàm remove_all vì khi xóa node cuối,
tail không được cập nhật. Ngoài ra, khi xóa node trùng nhau
liên tiếp, thuật toán có thể bỏ sót node.

Em không đồng ý với oldest vì khi bảng tin rỗng,
board.tail.value gây lỗi AttributeError.

Em giữ count_with_prefix vì các test trường hợp biên đều chạy đúng.
