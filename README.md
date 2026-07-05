# Thư Viện Cú Già - Game Quiz Python

## Mục lục

1. [Giới thiệu](#1-giới-thiệu)
2. [Cốt truyện](#2-cốt-truyện)
3. [Người học sẽ học được gì?](#3-người-học-sẽ-học-được-gì)
4. [Cấu trúc thư mục](#4-cấu-trúc-thư-mục)
5. [Cách cài đặt](#5-cách-cài-đặt)
6. [Cách chơi](#6-cách-chơi)
7. [Cách tự viết game từ đầu](#7-cách-tự-viết-game-từ-đầu)
8. [Đáp án game / cách test thắng](#8-đáp-án-game--cách-test-thắng)
9. [Cách test](#9-cách-test)
10. [Gợi ý nâng cấp](#10-gợi-ý-nâng-cấp)

---

## 1. Giới thiệu

**Thư Viện Cú Già** là game quiz Python terminal dành cho người mới học lập trình Python. Game nằm trong chuỗi bộ 4 game **CodeFit Quest** dành cho học viên FPT CodeFit.

Game được viết hoàn toàn bằng Python chuẩn, không dùng giao diện đồ họa, không dùng pygame, không dùng thư viện ngoài nào.

**Thông tin:**

- Tên game: Thư Viện Cú Già - Game Quiz Python
- File chính: `game2_cu_gia_quiz.py`
- Yêu cầu: Python 3.10 trở lên
- Chương: 2/4 trong chuỗi CodeFit Quest

---

## 2. Cốt truyện

Sau khi vượt qua **Khu Rừng Sói Đen** (Game 1), người chơi đến một nơi tĩnh lặng và cổ kính - **Thư Viện Cú Già**.

Người quản thư là một con Cú già khôn ngoan, luôn đắp chiếc áo choàng trí tuệ. Cú Già giữ **Mảnh Bản Đồ 2** - biểu tượng của **Danh Sách (List)** trong Python. Cú Già chỉ trao Mảnh Bản Đồ cho những ai hiểu kiến thức Python cơ bản.

Người chơi phải trả lời **5 câu hỏi trắc nghiệm** về các khái niệm Python cơ bản. Mỗi câu có 4 lựa chọn A/B/C/D. Người chơi có thể nhờ gợi ý, nhưng nếu dùng gợi ý thì điểm câu đó sẽ giảm nhẹ.

---

## 3. Người học sẽ học được gì?

Qua game này, người học sẽ nắm vững các kiến thức và kỹ năng Python sau:

- **list** - Danh sách chứa nhiều phần tử, mỗi phần tử có thể là bất kỳ kiểu nào
- **dictionary** - Cặp key-value để gom thông tin của một câu hỏi lại
- **for** - Vòng lặp duyệt qua từng phần tử trong danh sách
- **input()** - Nhận dữ liệu từ người dùng qua bàn phím
- **print()** - In nội dung ra màn hình terminal
- **.strip()** - Loại bỏ khoảng trắng thừa ở đầu và cuối chuỗi
- **.upper()** - Chuyển chuỗi thành chữ HOA, giúp xử lý input không phân biệt hoa thường
- **Tính điểm** - Cộng điểm dựa trên điều kiện có dùng gợi ý hay không
- **Điều kiện thắng/thua** - Dùng `if/else` để kiểm tra số câu đúng
- **Tổ chức chương trình với main()** - Gom toàn bộ logic vào hàm `main()`, gọi khi chạy file

---

## 4. Cấu trúc thư mục

```
D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2\
│
├── README.md                     -- File hướng dẫn chính (đang đọc)
├── README.docx                   -- Bản Word của README
├── game2_cu_gia_quiz.py          -- File code game chính
├── requirements.txt              -- Ghi chú không có thư viện ngoài
│
└── docs\
    ├── PLAN.md                   -- Plan triển khai dự án
    ├── PLAN.docx                 -- Bản Word của PLAN
    ├── HUONG_DAN_TU_VIET_GAME.md -- Hướng dẫn tự viết game chi tiết
    ├── HUONG_DAN_TU_VIET_GAME.docx
    ├── DAP_AN_GAME.md            -- Đáp án và cách test thắng
    ├── DAP_AN_GAME.docx
    ├── TEST_REPORT.md            -- Báo cáo test
    └── TEST_REPORT.docx
```

**Mỗi file `.docx` có cùng nội dung với file `.md` tương ứng, chỉ khác định dạng.**

---

## 5. Cách cài đặt

### Bước 1: Kiểm tra phiên bản Python

Mở terminal (PowerShell hoặc CMD) và chạy:

```powershell
python --version
```

Nếu thấy thông báo kiểu `Python 3.10.x` hoặc cao hơn là được. Nếu máy dùng lệnh `python3`, hãy chạy:

```bash
python3 --version
```

### Bước 2: Đi vào thư mục dự án

```powershell
cd D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
```

### Bước 3: Chạy game

```powershell
python game2_cu_gia_quiz.py
```

Hoặc nếu dùng python3:

```bash
python3 game2_cu_gia_quiz.py
```

**Lưu ý:** Game không cần cài thư viện nào. Chỉ cần Python 3.10 trở lên là chạy được ngay.

---

## 6. Cách chơi

### Luồng chơi game

1. **Mở đầu**: Game in tiêu đề "HỌC VIỆN CODEFIT - CHƯƠNG 2: THƯ VIỆN CÚ GIÀ" và nhiệm vụ.

2. **Nhập tên**: Người chơi nhập tên của mình. Nếu bỏ trống, mặc định là "CodeFitter".

3. **Câu hỏi 1-5**: Mỗi câu hỏi hiển thị nội dung và 4 lựa chọn A/B/C/D.

4. **Chọn đáp án**:
   - Nhập `A`, `B`, `C` hoặc `D` để trả lời.
   - Nhập `H` để xem gợi ý.

5. **Tính điểm**:
   - Trả lời đúng **không dùng gợi ý**: **10 điểm**.
   - Trả lời đúng **có dùng gợi ý**: **8 điểm**.
   - Trả lời **sai**: **0 điểm**.

6. **Kết quả cuối game**:
   - Đúng **ít nhất 4/5 câu** → Nhận **Mảnh Bản Đồ 2** (biểu tượng Danh Sách). Game gợi ý sang Game 3 - Hang Động Từ Khóa.
   - Đúng **dưới 4/5 câu** → Game thông báo cần ôn lại kiến thức.

### Các lệnh trong game

| Lệnh | Ý nghĩa |
|------|---------|
| A | Chọn đáp án A |
| B | Chọn đáp án B |
| C | Chọn đáp án C |
| D | Chọn đáp án D |
| H | Xem gợi ý cho câu hiện tại |
| (Enter trắng) | Nếu nhập tên trắng, mặc định là "CodeFitter" |

### Xử lý input sai

Nếu người chơi nhập ký tự không hợp lệ (khác A/B/C/D/H), game sẽ hiện thông báo "Lựa chọn không hợp lệ." và yêu cầu nhập lại. Game **không crash**.

---

## 7. Cách tự viết game từ đầu

Nếu bạn muốn tự viết lại game này từ đầu đến cuối, hãy đọc file:

```
docs/HUONG_DAN_TU_VIET_GAME.md
```

File này hướng dẫn **cực kỳ chi tiết** từng bước, giải thích từng dòng code, phù hợp cho người mới hoàn toàn.

Tóm tắt các bước:

1. **Tạo file Python** `game2_cu_gia_quiz.py`
2. **Tạo list QUESTIONS** - mỗi phần tử là một dictionary chứa câu hỏi, lựa chọn, đáp án, gợi ý
3. **Viết hàm ask_answer(question)** - hiển thị câu hỏi, in lựa chọn, nhận đáp án, xử lý phím H
4. **Viết hàm main()** - gọi ask_answer cho từng câu, tính điểm, kiểm tra thắng/thua
5. **Thêm điểm khởi đầu chương trình** - `if __name__ == "__main__": main()`
6. **Chạy và test game**

---

## 8. Đáp án game / cách test thắng

Game có **5 câu hỏi mặc định** với đáp án cố định.

### Bảng đáp án

| Câu | Đáp án đúng | Nội dung |
|-----|------------|---------|
| 1   | B          | print() |
| 2   | C          | int     |
| 3   | A          | if      |
| 4   | B          | for     |
| 5   | C          | []      |

### Luồng thắng nhanh (không dùng gợi ý)

Nhập lần lượt:

```
B
C
A
B
C
```

- Đúng 5/5 câu
- Tổng điểm: 50
- Nhận Mảnh Bản Đồ 2
- Gợi ý sang Hang Động Từ Khóa

### Luồng thắng có dùng gợi ý

Nhập lần lượt:

```
H
B
H
C
A
B
C
```

Giải thích:

- **Câu 1**: Nhập H (xem gợi ý) → Nhập B (đúng) → **8 điểm**
- **Câu 2**: Nhập H (xem gợi ý) → Nhập C (đúng) → **8 điểm**
- **Câu 3**: Không dùng gợi ý → Nhập A (đúng) → **10 điểm**
- **Câu 4**: Không dùng gợi ý → Nhập B (đúng) → **10 điểm**
- **Câu 5**: Không dùng gợi ý → Nhập C (đúng) → **10 điểm**

Kết quả: Đúng 5/5 câu, tổng điểm **46**, vẫn thắng.

### Luồng thua

Nhập:

```
A
A
A
A
A
```

- Chỉ đúng câu 3 (A)
- Tổng điểm: 10
- Không đủ 4/5 câu → Game báo cần ôn lại kiến thức

---

## 9. Cách test

### Kiểm tra cú pháp Python

```powershell
cd D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
python -m py_compile game2_cu_gia_quiz.py
```

Nếu không có thông báo lỗi nào, cú pháp Python hoàn toàn chính xác.

### Chạy game bình thường

```powershell
cd D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
python game2_cu_gia_quiz.py
```

### Các test case cần chạy

1. **Luồng thắng nhanh**: Nhập B, C, A, B, C → Kết quả 50 điểm, thắng
2. **Luồng thắng có gợi ý**: Nhập H, B, H, C, A, B, C → Kết quả 46 điểm, thắng
3. **Luồng thua**: Nhập A, A, A, A, A → Kết quả 10 điểm, thua
4. **Input không hợp lệ E**: Khi nhập E, game báo lỗi và hỏi lại
5. **Input số 123**: Game báo lỗi và hỏi lại
6. **Input h chữ thường**: Game hiểu là H, hiện gợi ý
7. **Input H nhiều lần**: Lần 1 hiện gợi ý, lần 2 báo đã dùng rồi
8. **Tên trống**: Game mặc định đặt tên là "CodeFitter"

---

## 10. Gợi ý nâng cấp

Nếu bạn đã hoàn thành game cơ bản và muốn nâng cấp, đây là các ý tưởng:

1. **Thêm lựa chọn chơi lại** - Sau khi kết thúc, hỏi người chơi có muốn chơi lại không
2. **Lưu điểm cao nhất** - Ghi điểm cao nhất vào file `.txt`, đọc và hiển thị khi bắt đầu
3. **Thêm nhiều câu hỏi** - Mở rộng danh sách QUESTIONS lên 10-20 câu
4. **Random thứ tự câu hỏi** - Dùng `random.shuffle()` để xáo trộn thứ tự
5. **Random thứ tự đáp án** - Xáo trộn các lựa chọn để tránh học vẹt
6. **Thêm chế độ chơi** - Dễ (trả lời đúng được 15 điểm), Thường (10 điểm), Khó (5 điểm)
7. **Thêm giải thích sau mỗi câu** - Sau khi trả lời, hiện giải thích tại sao đáp án đó đúng

---

## Liên kết game trong chuỗi CodeFit Quest

- **Game 1**: Khu Rừng Sói Đen - Học print, input, if, for, số nguyên
- **Game 2**: Thư Viện Cú Già - Học list, dictionary, quiz, tính điểm *(bạn đang ở đây)*
- **Game 3**: Hang Động Từ Khóa - Học chuỗi, set, vòng lặp while
- **Game 4**: Mê Cung CodeFit - Tổng hợp dictionary, function, inventory, text adventure

Chúc bạn học Python vui vẻ!
