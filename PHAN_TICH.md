# Phân tích và thiết kế: Hasaki Cart Merge CLI

## 1. Input / Output của từng chức năng

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem giỏ | Không cần dữ liệu | In các cặp `SKU xSỐ` theo thứ tự thêm SKU lần đầu; giỏ rỗng in `Giỏ hàng trống.` | Không có lỗi nghiệp vụ. |
| Thêm sản phẩm | Một dòng `SKU xSỐ` | Chuẩn hóa SKU thành chữ hoa; thêm mới hoặc cộng số lượng; in `Giỏ có SKU xSỐ.` | Sai định dạng, SKU không đủ 4-10 ký tự, ký tự lạ, thiếu `x`, số lượng ngoài 1-50: `Dòng sản phẩm sai dạng: <dòng>`. Tổng vượt 50: `Mỗi sản phẩm tối đa 50 cái: <SKU>`. Giỏ giữ nguyên khi lỗi. |
| Bỏ sản phẩm | SKU, không phân biệt hoa thường | Xóa SKU khỏi dict; in `Đã bỏ 1 sản phẩm.` | SKU không có: `Giỏ không có <SKU>`. |
| Dán nhiều dòng | Nhiều dòng `SKU xSỐ`, ngăn cách bằng `;` | Kiểm tra toàn bộ, sau đó gộp; in số dòng đã xử lý và số SKU khác nhau trong giỏ. | Chỉ một dòng sai hoặc làm tổng vượt 50 thì báo lỗi tương ứng và không thay đổi bất kỳ phần nào của giỏ. Dòng rỗng cũng không hợp lệ. |
| Đo bộ nhớ | Các giá trị n: 1.000, 10.000, 100.000 | In kích thước vùng chứa list, set, dict bằng `sys.getsizeof`. | Không tính bộ nhớ của các chuỗi SKU nằm bên trong. |
| Thoát | Lựa chọn `6` | In `Đã lưu giỏ hàng. Tạm biệt!` và kết thúc. | Lựa chọn ngoài 1-6 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi quay lại menu. |

## 2. Luồng chương trình

1. Khởi tạo dict theo thứ tự `SRM0101: 2`, `TONER22: 1`.
2. In menu, đọc lựa chọn. Mỗi lượt xử lý nằm trong `try/except ValueError` để lỗi dữ liệu không làm chương trình dừng.
3. Khi thêm, dùng biểu thức chính quy kiểm tra toàn bộ dòng, chuẩn hóa SKU thành chữ hoa, tính số lượng mới trước khi cập nhật. Nếu vượt 50 thì báo lỗi và không ghi dict.
4. Khi bỏ, chuẩn hóa SKU rồi kiểm tra tồn tại trước khi xóa.
5. Khi dán nhiều dòng, tách bằng dấu `;`, phân tích tất cả dòng, rồi gộp trên bản sao của dict. Chỉ sau khi mọi dòng hợp lệ mới thay nội dung giỏ thật bằng bản sao đã xử lý. Đây là cách bảo đảm thao tác nguyên tử: lỗi ở bất kỳ dòng nào thì giỏ ban đầu không đổi.
6. Khi đo bộ nhớ, tạo cùng n SKU khác nhau rồi đo riêng ba vùng chứa bằng `sys.getsizeof`.
7. Lựa chọn 6 kết thúc vòng lặp.

## 3. Số đo bộ nhớ trên máy thực hiện

Máy chạy Python 3.13. `sys.getsizeof` chỉ đo vùng chứa, không cộng kích thước các đối tượng chuỗi SKU.

| n | list (byte) | set (byte) | dict (byte) |
|---:|---:|---:|---:|
| 1.000 | 8.856 | 32.984 | 26.032 |
| 10.000 | 85.176 | 524.504 | 207.616 |
| 100.000 | 800.984 | 4.194.520 | 3.844.864 |

Tại n = 100.000, set dùng khoảng **5,24 lần** bộ nhớ list; dict dùng khoảng **4,80 lần**. Tỉ lệ thay đổi theo n do cách Python cấp phát và mở rộng vùng chứa.

## 4. Dict so với list các cặp

- **dict SKU -> số lượng:** tra cứu SKU và cập nhật số lượng trung bình O(1). Khi SKU mới, thêm khóa trung bình O(1). Python bảo đảm dict giữ thứ tự chèn khóa (từ Python 3.7), nên SKU trùng được cập nhật tại vị trí cũ, không bị chuyển xuống cuối.
- **list các cặp (SKU, số lượng):** phải duyệt lần lượt để tìm SKU trùng, mất O(n) cho mỗi lần thêm. Nếu không tìm thấy thì mới append. Với m lần thêm vào giỏ lớn, cách này có thể tốn O(mn) trong trường hợp giỏ có n SKU.
- **Lưu ý:** O(1) của dict là độ phức tạp trung bình; trường hợp va chạm hash xấu có thể chậm hơn. Việc xóa rồi thêm lại một SKU sẽ tạo vị trí chèn mới, nhưng chức năng gộp trùng không xóa khóa nên thứ tự được giữ ổn định.

## 5. Đánh đổi bộ nhớ và tốc độ

Set và dict tiêu thụ bộ nhớ lớn hơn list vì cần bảng băm và vùng dự phòng để tra cứu nhanh. Với giỏ hàng vài nghìn đến hàng chục nghìn SKU, đổi thêm bộ nhớ lấy thao tác tra cứu/cộng số lượng trung bình O(1) là hợp lý. Bài toán yêu cầu 100.000 lượt thêm vào 20.000 SKU trong 2 giây; list phải quét tuyến tính mỗi lượt, trong khi dict tra cứu trực tiếp theo khóa. Do đó dict phù hợp hơn rõ rệt cho nghiệp vụ này. Cần lưu ý số đo `getsizeof` chỉ là vùng chứa, không phải tổng RAM của toàn bộ cấu trúc và các chuỗi khóa.
