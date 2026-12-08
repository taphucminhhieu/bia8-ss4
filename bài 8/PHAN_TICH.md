# Phân tích lỗi: mã giới thiệu bạn bè

## 1. Chạy tay valid_chars("@B") và valid_chars("A@")

| Lời gọi | Chuỗi | Giá trị trả về |
| --------- | ------ | ------------------ |
| 1         | "@B"   | False or True      |
| 2         | 'B'    | True or True       |
| 3         | ''     | True               |
| 4         | 'A@'   | True or True       |
| 5         | '@'    | False or True      |
| 6         | ''     | True               |

Hàm hiện tại đang kiểm tra: hàm đang kiểm tra có ít nhaát một ký tự đều hợp lệ hay 0 thay cho việc kiểm tra tất cả ký tự đều hợp lệ 

Phần ghép đúng: đổi or thành and để tất cả đều phải hợp lệ 

## 2. Cơ sở của valid_chars

code =='' trả về True là đúng rồi vì chuỗi rỗng không có ký tự nào sai yêu càu. Còn nếu trả về False thì khi dùng and tất cả mã đều trả về False do cuối dung đệ quy gặp chuỗi rỗng 

## 3. Chạy tay count_digit_chars("MOMO100")

Kết quả cho thấy là 1 vì code đang kiểm tra là '123456789' , không tính số '0'

sửa lại là dùng Digits('0123456789') để đém tất cả chữ số từ 0 - 9 

## 4. Điều kiện độ dài; độ dài biên

Điều kiện hiện tại đang sau tại  `len(code) > 6` , nó làm cho mã chỉ có đúng 6 kỹ tự . Sửa lại là `(len(code) >= 6`

## 5. is_valid_code("") và thứ tự điều kiện

Nếu đưa `code[0]` lên trước điều kiện độ dài, chuỗi rỗng sẽ gây `IndexError` vì không có ký tự đầu tiên.

## 6. Bảng thử

| Mã         | Mã hiện tại  | Mong đợi      | Quy định liên quan      |
| ----------- | --------------- | --------------- | -------------------------- |
| MOMO2024    | Hợp lệ        | Hợp lệ        | Đúng tất cả quy định |
| MOMO@24     | Hợp lệ        | Không hợp lệ | Chứa ký tự @            |
| MOMO10      | Không hợp lệ | Hợp lệ        | Đúng 6 ký tự           |
| AB1234      | Không hợp lệ | Hợp lệ        | Đúng 6 ký tự           |
| MOMO100     | Không hợp lệ | Hợp lệ        | Có chữ số 0             |
| 1MOMO23     | Không hợp lệ | Không hợp lệ | Bắt đầu bằng chữ số  |
| MOMOVN      | Không hợp lệ | Không hợp lệ | Không có chữ số        |
| ""          | Không hợp lệ | Không hợp lệ | Chuỗi rỗng               |
| A1234      | Không hợp lệ | Không hợp lệ | Dưới 6 ký tự           |
| A12345      | Không hợp lệ | Hợp lệ        | Đúng 6 ký tự           |
| A123456789  | Hợp lệ        | Hợp lệ        | Đúng 10 ký tự          |
| A1234567890 | Không hợp lệ | Không hợp lệ | Vượt quá 10 ký tự     |
