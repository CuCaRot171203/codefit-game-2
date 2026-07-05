# Đáp án Game 2 - Thư Viện Cú Già

## Giới thiệu

File này ghi chi tiết đáp án của game để người học có thể kiểm tra kết quả hoặc test game.

---

## Bảng đáp án đầy đủ

| Câu | Đáp án đúng | Nội dung câu hỏi | Đáp án đúng là gì? |
|-----|------------|-----------------|-------------------|
| 1   | B          | Trong Python, hàm nào dùng để in ra màn hình? | `print()` |
| 2   | C          | Kiểu dữ liệu nào dùng cho số nguyên? | `int` |
| 3   | A          | Câu lệnh nào kiểm tra điều kiện? | `if` |
| 4   | B          | Vòng lặp nào thường dùng khi biết trước số lần lặp? | `for` |
| 5   | C          | Danh sách trong Python được đặt trong cặp ký tự nào? | `[]` (ngoặc vuông) |

---

## Luồng thắng nhanh (không dùng gợi ý)

Đây là cách thắng nhanh nhất: chỉ cần nhập đúng 5 đáp án.

### Input cần nhập

```
CodeFit
B
C
A
B
C
```

### Diễn giải từng bước

| Bước | Người dùng nhập | Kết quả |
|------|----------------|---------|
| Nhập tên | CodeFit | Tên được ghi nhận |
| Câu 1 | B | Đúng → `print()` → +10 điểm |
| Câu 2 | C | Đúng → `int` → +10 điểm |
| Câu 3 | A | Đúng → `if` → +10 điểm |
| Câu 4 | B | Đúng → `for` → +10 điểm |
| Câu 5 | C | Đúng → `[]` → +10 điểm |

### Kết quả mong muốn

```
HỌC VIỆN CODEFIT - CHƯƠNG 2: THƯ VIỆN CÚ GIÀ
Nhiệm vụ: trả lời câu hỏi để giải mã Mảnh Bản Đồ 2.
Tên học viên: CodeFit

Trong Python, hàm nào dùng để in ra màn hình?
  A. input()
  B. print()
  C. len()
  D. int()
Chọn A/B/C/D hoặc H để xem gợi ý: B
Đúng! Bạn nhận 10 điểm.

(4 câu tiếp theo tương tự...)

=== KẾT QUẢ ===
CodeFit trả lời đúng 5/5 câu.
Tổng điểm: 50
Cú Già trao cho bạn Mảnh Bản Đồ 2: biểu tượng Danh Sách.
Gợi ý chương sau: lời nguyền hang động chỉ bị phá khi bạn đoán đúng từ khóa.
```

---

## Luồng thắng có dùng gợi ý

Nếu người chơi dùng gợi ý, vẫn thắng nhưng điểm thấp hơn.

### Input cần nhập

```
CodeFit
H
B
H
C
A
B
C
```

### Diễn giải từng bước

| Bước | Người dùng nhập | Kết quả |
|------|----------------|---------|
| Tên | CodeFit | Tên được ghi nhận |
| Câu 1 | H | Gợi ý hiện ra |
| Câu 1 | B | Đúng → đã dùng gợi ý → **+8 điểm** |
| Câu 2 | H | Gợi ý hiện ra |
| Câu 2 | C | Đúng → đã dùng gợi ý → **+8 điểm** |
| Câu 3 | A | Đúng → không dùng gợi ý → **+10 điểm** |
| Câu 4 | B | Đúng → không dùng gợi ý → **+10 điểm** |
| Câu 5 | C | Đúng → không dùng gợi ý → **+10 điểm** |

### Kết quả mong muốn

```
=== KẾT QUẢ ===
CodeFit trả lời đúng 5/5 câu.
Tổng điểm: 46
Cú Già trao cho bạn Mảnh Bản Đồ 2: biểu tượng Danh Sách.
Gợi ý chương sau: lời nguyền hang động chỉ bị phá khi bạn đoán đúng từ khóa.
```

### So sánh điểm

| Luồng | Điểm tổng | Số câu đúng |
|-------|----------|------------|
| Không gợi ý | 50 | 5/5 |
| Có gợi ý (2 câu) | 46 | 5/5 |
| Khác biệt | -4 điểm | 0 |

---

## Luồng thua

Nếu người chơi trả lời sai nhiều hơn 1 câu (đúng dưới 4/5) thì thua.

### Input cần nhập

```
CodeFit
A
A
A
A
A
```

### Diễn giải từng bước

| Bước | Người dùng nhập | Kết quả |
|------|----------------|---------|
| Câu 1 | A | Sai → đáp án đúng B |
| Câu 2 | A | Sai → đáp án đúng C |
| Câu 3 | A | **Đúng** → +10 điểm (câu này A = if là đúng) |
| Câu 4 | A | Sai → đáp án đúng B |
| Câu 5 | A | Sai → đáp án đúng C |

### Kết quả mong muốn

```
=== KẾT QUẢ ===
CodeFit trả lời đúng 1/5 câu.
Tổng điểm: 10
Bạn cần ôn lại biến, kiểu dữ liệu, if và vòng lặp.
```

---

## Test input không hợp lệ

### Test 1: Nhập E

```
CodeFit
E
B
C
A
B
C
```

**Kết quả mong muốn:**

- Khi nhập E: in `Lựa chọn không hợp lệ.`
- Game hỏi lại câu hiện tại (vẫn là câu 1)
- Sau đó nhập B → câu 1 được trả lời đúng
- Game tiếp tục bình thường qua các câu tiếp

### Test 2: Nhập số 123

```
CodeFit
123
B
C
A
B
C
```

**Kết quả mong muốn:**

- Khi nhập 123: in `Lựa chọn không hợp lệ.`
- Game hỏi lại câu hiện tại
- Không crash, không lỗi

### Test 3: Nhập khoảng trắng

```
CodeFit

B
C
A
B
C
```

**Kết quả mong muốn:**

- Nhấn Enter ngay (không nhập gì): `.strip()` loại bỏ khoảng trắng, chuỗi rỗng
- Chuỗi rỗng không nằm trong ["A", "B", "C", "D", "H"]
- In `Lựa chọn không hợp lệ.`
- Game hỏi lại

### Test 4: Nhập h chữ thường

```
CodeFit
h
B
C
A
B
C
```

**Kết quả mong muốn:**

- Nhập `h` → `.strip().upper()` → `H`
- Game hiểu là phím gợi ý
- Hiện gợi ý của câu 1
- Câu 1 nếu trả lời đúng chỉ nhận **8 điểm** (không phải 10)

### Test 5: Nhập H nhiều lần cho cùng một câu

```
CodeFit
H
H
B
C
A
B
C
```

**Kết quả mong muốn:**

- Lần 1 nhập H: hiện `Gợi ý: Bạn đã dùng nó để chào người chơi ở game 1.`
- Lần 2 nhập H: hiện `Bạn đã dùng gợi ý cho câu này rồi.`
- Câu 1 nếu trả lời đúng vẫn chỉ nhận **8 điểm** (không phải 10)

### Test 6: Tên trống

```
(minh enter ngay)

B
C
A
B
C
```

**Kết quả mong muốn:**

- Nhấn Enter ngay khi hỏi tên: chuỗi rỗng sau `.strip()`
- `"" or "CodeFitter"` → dùng giá trị "CodeFitter"
- Kết quả hiển thị: `CodeFitter trả lời đúng 5/5 câu.`

---

## Tóm tắt các luồng test

| STT | Mô tả | Input | Kết quả mong muốn |
|-----|-------|-------|-------------------|
| 1 | Thắng nhanh | B C A B C | 50 điểm, thắng |
| 2 | Thắng có gợi ý | H B H C A B C | 46 điểm, thắng |
| 3 | Thua | A A A A A | 10 điểm, thua |
| 4 | Input E | E B C A B C | Báo lỗi, hỏi lại |
| 5 | Input 123 | 123 B C A B C | Báo lỗi, hỏi lại |
| 6 | Khoảng trắng | (Enter) B C A B C | Báo lỗi, hỏi lại |
| 7 | h thường | h B C A B C | Hiểu là H, gợi ý |
| 8 | H nhiều lần | H H B C A B C | Lần 2 báo đã dùng |
| 9 | Tên trống | (Enter) B C A B C | Tên mặc định CodeFitter |

---

## Ghi chú cho người học

Khi tự viết game, hãy đảm bảo code xử lý đúng các trường hợp test trên. Nếu game crash khi nhập E, 123 hoặc khoảng trắng, nghĩa là phần xử lý input trong hàm `ask_answer` chưa đúng. Hãy kiểm tra lại vòng lặp `while True` và điều kiện `if answer in letters`.
