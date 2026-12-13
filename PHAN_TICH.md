# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | Lựa chọn (chuỗi), cần là 1, 2, 3 hoặc 4 | In lại menu sau mỗi thao tác | Bẫy 5: gõ `x`, để trống hoặc số ngoài 1-4 → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi hiện lại menu |
| 1. Xem các mẫu in | Không nhập | Mỗi mẫu một dòng: `1. Khách: {ten_khach} - Đơn [ma_don]`, `2. ...`, `3. ...` | Không có bẫy; mẫu mới thêm hiện thêm dòng số 4 |
| 2. Thêm mẫu in | Một dòng văn bản (chuỗi) | `Đã thêm mẫu 4.` (số = số mẫu hiện có) | Mẫu trống / chỉ khoảng trắng / dài hơn 200 ký tự (bẫy 5) → `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`. Mẫu sai ngoặc (bẫy 1, 3, 4) hoặc nháy kép (bẫy 2) → `Lỗi: <thông báo của check_template>`, ví dụ `Lỗi: Vị trí 6: dấu '{' chưa được đóng`. Mẫu không được thêm |
| 3. Kiểm tra một mẫu (menu phụ) | Cách kiểm tra (`1` hoặc `2`), rồi một dòng mẫu in | Cách 1: `Hợp lệ`. Cách 2: `Hợp lệ` | Menu phụ sai (bẫy 5) → `Lựa chọn không hợp lệ.` rồi về menu chính, không hỏi mẫu. Mẫu trống / quá dài → `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`. Cách 1 gặp lỗi → `Không hợp lệ`. Cách 2 gặp lỗi → thông báo lỗi đầu tiên: `([)]` → `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`; `a)(` → `Vị trí 2: dấu ')' không có dấu mở`; `{[(` → `Vị trí 3: dấu '(' chưa được đóng`; `"{" "}"` → `Hợp lệ`; `Lời cảm ơn "hẹn gặp lại` → `Vị trí 12: dấu nháy kép chưa được đóng` |
| 4. Thoát | Không nhập | `Đã lưu các mẫu in. Tạm biệt!` rồi kết thúc chương trình | Không có bẫy |

Vị trí luôn đếm từ 1 theo ký tự của mẫu sau khi bỏ khoảng trắng hai đầu.

## 2. Luồng chương trình

Luồng chính (`main`):

```
templates = make_templates()
lặp lại:
    in menu chính
    đọc lựa chọn
    nếu 1: in các mẫu có đánh số
    nếu 2: đọc mẫu; thử add_template; thành công in "Đã thêm mẫu <n>."; gặp ValueError in "Lỗi: <thông báo>"
    nếu 3: hỏi cách kiểm tra; nếu không phải 1 hoặc 2 in "Lựa chọn không hợp lệ." rồi về menu
           đọc mẫu; clean (lỗi thì in "Lỗi: ..." rồi về menu)
           cách 1: in "Hợp lệ" hoặc "Không hợp lệ"
           cách 2: in thông báo lỗi đầu tiên, hoặc "Hợp lệ" nếu không có lỗi
    nếu 4: in lời chào, dừng
    ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Thuật toán `check_template(text)` (một lượt từ trái sang phải):

```
stack = LinkedStack rỗng; in_quote = False; position = 0
với mỗi ký tự ch trong text:
    position tăng 1
    nếu ch là nháy kép:
        nếu đang trong nháy kép: đóng lại (in_quote = False)
        ngược lại: mở (in_quote = True), nhớ quote_pos = position
    ngược lại nếu đang trong nháy kép: bỏ qua ký tự
    ngược lại nếu ch là ngoặc mở: push (ch, position)
    ngược lại nếu ch là ngoặc đóng:
        nếu stack rỗng: trả "Vị trí <position>: dấu '<ch>' không có dấu mở"
        lấy đỉnh (open_ch, open_pos)
        nếu open_ch không phải ngoặc mở tương ứng với ch:
            trả "Vị trí <position>: dấu '<ch>' không khớp với '<open_ch>' ở vị trí <open_pos>"
        pop
hết chuỗi:
    nếu còn nháy kép mở: trả "Vị trí <quote_pos>: dấu nháy kép chưa được đóng"
    nếu stack không rỗng: trả "Vị trí <vị trí đỉnh>: dấu '<ngoặc đỉnh>' chưa được đóng"
    trả None (hợp lệ)
```

Gặp lỗi là trả về ngay nên luôn báo lỗi đầu tiên (bẫy 3: `a)(` dừng ở vị trí 2). Khi còn nhiều ngoặc mở, đỉnh ngăn xếp là ngoặc mở gần cuối nhất (bẫy 4: `{[(` báo vị trí 3).

## 3. Chạy tay check_template

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (6) | `(`@6 | Ngoặc mở: push |
| | `]` (10) | `(`@6 | Đỉnh là `(`, ngoặc đóng `]` cần `[` → không khớp. Dừng: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6` |
| `([)]` | `(` (1) | `(`@1 | Ngoặc mở: push |
| | `[` (2) | `(`@1, `[`@2 | Ngoặc mở: push |
| | `)` (3) | `(`@1, `[`@2 | Đỉnh là `[`, ngoặc đóng `)` cần `(` → không khớp. Dừng: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |

Các ký tự không phải ngoặc (chữ, số, khoảng trắng, `%`) không làm thay đổi ngăn xếp nên không ghi trong bảng.

## 4. Big-O, bộ nhớ

**Vì sao chỉ đếm số ngoặc là không đủ.** Đếm chỉ so số ngoặc mở với số ngoặc đóng, không biết thứ tự và loại ngoặc. `([)]` có 2 mở, 2 đóng, mỗi loại mở đóng bằng nhau nhưng vẫn sai vì `)` đóng khi ngoặc mở gần nhất là `[`. `a)(` cũng đủ số lượng nhưng ngoặc đóng đứng trước ngoặc mở. Phép đếm còn không biết lỗi nằm ở vị trí nào và không xử lý được phần nháy kép nguyên văn. Ngăn xếp nhớ đúng thứ tự mở nên ngoặc đóng chỉ hợp lệ khi khớp với ngoặc mở gần nhất chưa đóng, đồng thời ta biết vị trí của ngoặc mở đó.

**Độ phức tạp thời gian.** Gọi n là độ dài mẫu. Mỗi ký tự được đọc đúng một lần; mỗi thao tác push, pop, peek, is_empty, size của LinkedStack chỉ đổi vài con trỏ nên là O(1). Vậy `check_template` chạy O(n), `is_balanced` cũng O(n), `add_template` O(n) vì gồm `clean` và `check_template`.

**Bộ nhớ ngăn xếp.** Ngăn xếp chỉ chứa ngoặc mở chưa đóng, nên cần O(n) trong trường hợp xấu nhất. Nhiều nhất khi mẫu gồm toàn ngoặc mở nằm ngoài nháy kép, ví dụ `{[(` hoặc 200 ký tự `(`; khi đó ngăn xếp có đúng n phần tử. Với mẫu hợp lệ, ngăn xếp cao nhất bằng mức lồng ngoặc sâu nhất, ví dụ `{[()]}` có tối đa 3 phần tử. Với mẫu như `(a)(b)(c)` ngăn xếp không bao giờ quá 1 phần tử. Vì `clean` giới hạn mẫu tối đa 200 ký tự nên ngăn xếp không quá 200 phần tử.
