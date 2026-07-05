# Hướng dẫn tự viết Game 2 - Thư Viện Cú Già từ đầu đến cuối

## Mục lục

1. [Giới thiệu](#giới-thiệu)
2. [Bước 1: Tạo file Python](#bước-1-tạo-file-python)
3. [Bước 2: Tạo danh sách câu hỏi QUESTIONS](#bước-2-tạo-danh-sách-câu-hỏi-questions)
4. [Bước 3: Viết hàm ask_answer](#bước-3-viết-hàm-ask_answerquestion)
5. [Bước 4: Viết hàm main](#bước-4-viết-hàm-main)
6. [Bước 5: Thêm điểm bắt đầu chương trình](#bước-5-thêm-điểm-bắt-đầu-chương-trình)
7. [Bước 6: Ghép code hoàn chỉnh](#bước-6-ghép-code-hoàn-chỉnh)
8. [Bước 7: Chạy game](#bước-7-chạy-game)
9. [Bước 8: Test game](#bước-8-test-game)

---

## Giới thiệu

File này hướng dẫn bạn tự viết game **Thư Viện Cú Già** từ đầu đến cuối. Mỗi bước đều được giải thích chi tiết, phù hợp cho người mới hoàn toàn.

Sau khi hoàn thành, bạn sẽ có file `game2_cu_gia_quiz.py` chạy được.

---

## Bước 1: Tạo file Python

### Tạo file mới

Mở thư mục dự án:

```
D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
```

Tạo file mới tên: `game2_cu_gia_quiz.py`

Bạn có thể tạo bằng terminal:

```powershell
cd D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
type nul > game2_cu_gia_quiz.py
```

Hoặc mở bằng VS Code / Cursor:

```powershell
code D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2\game2_cu_gia_quiz.py
```

### File rỗng ban đầu

Mở file, lúc này file trống. Chúng ta sẽ viết code vào.

---

## Bước 2: Tạo danh sách câu hỏi QUESTIONS

### Giải thích kiến thức

Trước khi viết, cần hiểu 3 khái niệm:

**1. List (Danh sách)**

List là một "hộp chứa" nhiều phần tử. Ký hiệu là `[ ]` (ngoặc vuông).

```python
# Ví dụ: danh sách số
numbers = [1, 2, 3, 4, 5]

# Ví dụ: danh sách chuỗi
fruits = ["apple", "banana", "cherry"]
```

**2. Dictionary (Từ điển)**

Dictionary là cặp key-value, giống như từ điển Anh-Việt. Mỗi từ (key) có nghĩa (value) tương ứng. Ký hiệu là `{ }` (ngoặc nhọn).

```python
# Ví dụ: thông tin một học sinh
student = {
    "name": "Minh",
    "age": 18,
    "score": 9.5
}
```

Để lấy giá trị, dùng `student["name"]` → ra "Minh".

**3. QUESTIONS là list chứa dictionary**

Trong game này, `QUESTIONS` là một list. Mỗi phần tử trong list là một dictionary chứa thông tin của một câu hỏi.

### Viết QUESTIONS

Thêm đoạn code sau vào file:

```python
QUESTIONS = [
    {
        "question": "Trong Python, hàm nào dùng để in ra màn hình?",
        "choices": ["input()", "print()", "len()", "int()"],
        "answer": "B",
        "hint": "Bạn đã dùng nó để chào người chơi ở game 1.",
    },
]
```

Giải thích từng dòng:

```python
QUESTIONS = [              # Bắt đầu danh sách QUESTIONS
    {                      # Phần tử 1: là một dictionary
        "question": "...", # Key "question": nội dung câu hỏi
        "choices": [...],  # Key "choices": danh sách 4 lựa chọn
        "answer": "B",     # Key "answer": đáp án đúng (A/B/C/D)
        "hint": "...",     # Key "hint": gợi ý khi nhập H
    },                     # Hết phần tử 1
]
```

### Thêm đầy đủ 5 câu hỏi

Thêm đủ 5 câu hỏi, code hoàn chỉnh:

```python
QUESTIONS = [
    {
        "question": "Trong Python, hàm nào dùng để in ra màn hình?",
        "choices": ["input()", "print()", "len()", "int()"],
        "answer": "B",
        "hint": "Bạn đã dùng nó để chào người chơi ở game 1.",
    },
    {
        "question": "Kiểu dữ liệu nào dùng cho số nguyên?",
        "choices": ["str", "float", "int", "bool"],
        "answer": "C",
        "hint": "Số lượt chơi, điểm số thường dùng kiểu này.",
    },
    {
        "question": "Câu lệnh nào kiểm tra điều kiện?",
        "choices": ["if", "for", "def", "import"],
        "answer": "A",
        "hint": "Nếu đúng thì làm việc này, nếu sai thì làm việc khác.",
    },
    {
        "question": "Vòng lặp nào thường dùng khi biết trước số lần lặp?",
        "choices": ["while", "for", "try", "return"],
        "answer": "B",
        "hint": "Game 1 dùng nó để lặp qua từng lượt đoán.",
    },
    {
        "question": "Danh sách trong Python được đặt trong cặp ký tự nào?",
        "choices": ["()", "{}", "[]", "<>"],
        "answer": "C",
        "hint": "Danh sách câu hỏi của game này dùng ký tự đó.",
    },
]
```

**Lưu ý quan trọng:**
- `answer` phải là một trong "A", "B", "C", "D"
- 4 lựa chọn trong `choices` phải đúng thứ tự A, B, C, D tương ứng vị trí 0, 1, 2, 3
- `hint` phải là một gợi ý thực sự giúp người chơi tìm ra đáp án

---

## Bước 3: Viết hàm ask_answer(question)

### Giải thích kiến thức

**Hàm (Function)** là một khối code được đặt tên, có thể gọi lại nhiều lần.

```python
def ten_ham(tham_so):
    # Code bên trong hàm
    return gia_tri  # Trả về kết quả
```

**Vòng lặp while True** tạo một vòng lặp vô hạn. Vòng lặp chỉ dừng khi gặp lệnh `return` hoặc `break`.

**zip()** ghép 2 danh sách lại theo từng cặp:

```python
letters = ["A", "B", "C", "D"]
choices = ["apple", "banana", "cherry", "date"]

for letter, choice in zip(letters, choices):
    print(f"{letter}. {choice}")
# Kết quả:
# A. apple
# B. banana
# C. cherry
# D. date
```

### Viết hàm từng phần

**Phần 1: In câu hỏi**

```python
def ask_answer(question):
    print("\n" + question["question"])
```

Giải thích:
- `def ask_answer(question):` - khai báo hàm có tham số `question`
- `question` khi được truyền vào sẽ là một dictionary
- `question["question"]` - lấy giá trị của key "question" trong dictionary đó
- `print("\n" + ...)` - in kèm một dòng trắng phía trên cho đẹp

**Phần 2: In 4 lựa chọn**

```python
    letters = ["A", "B", "C", "D"]

    for letter, choice in zip(letters, question["choices"]):
        print(f"  {letter}. {choice}")
```

Giải thích:
- `letters = ["A", "B", "C", "D"]` - danh sách 4 chữ cái để đánh dấu lựa chọn
- `zip(letters, question["choices"])` - ghép từng cặp A với lựa chọn 0, B với lựa chọn 1...
- `for letter, choice in zip(...)` - duyệt từng cặp
- `print(f"  {letter}. {choice}")` - in ra "  A. input()" với 2 khoảng trắng phía trước

**Phần 3: Khởi tạo biến theo dõi gợi ý**

```python
    used_hint = False
```

Giải thích:
- `used_hint = False` - biến này cho biết người chơi đã dùng gợi ý cho câu hiện tại chưa
- Khi bắt đầu câu mới, chưa dùng gợi ý → `False`

**Phần 4: Vòng lặp nhận đáp án**

```python
    while True:
        answer = input("Chọn A/B/C/D hoặc H để xem gợi ý: ").strip().upper()
```

Giải thích:
- `input(...)` - dừng chương trình, chờ người dùng nhập rồi nhấn Enter
- `.strip()` - loại bỏ khoảng trắng thừa ở đầu và cuối chuỗi
- `.upper()` - chuyển thành chữ HOA
- Ví dụ: nếu người dùng nhập "  b  " → `.strip()` → "b" → `.upper()` → "B"

**Phần 5: Xử lý phím H (gợi ý)**

```python
        if answer == "H":
            if not used_hint:
                print("Gợi ý:", question["hint"])
                used_hint = True
            else:
                print("Bạn đã dùng gợi ý cho câu này rồi.")
            continue
```

Giải thích:
- `if answer == "H":` - nếu người chơi nhập H
- `if not used_hint:` - nếu chưa dùng gợi ý
  - `print("Gợi ý:", question["hint"])` - in gợi ý
  - `used_hint = True` - đánh dấu đã dùng gợi ý
- `else:` - nếu đã dùng gợi ý rồi
  - In thông báo đã dùng rồi
- `continue` - quay lại đầu vòng lặp, hỏi tiếp (chưa trả lời)

**Phần 6: Xử lý đáp án A/B/C/D**

```python
        if answer in letters:
            return answer, used_hint
```

Giải thích:
- `if answer in letters:` - nếu đáp án là một trong A, B, C, D
- `return answer, used_hint` - trả về 2 giá trị: đáp án người chơi chọn và có dùng gợi ý hay không

**Phần 7: Xử lý input sai**

```python
        print("Lựa chọn không hợp lệ.")
```

Giải thích:
- Nếu không phải H và không phải A/B/C/D thì in lỗi
- Vòng lặp `while True` tiếp tục, hỏi lại người chơi

### Hàm hoàn chỉnh

```python
def ask_answer(question):
    print("\n" + question["question"])
    letters = ["A", "B", "C", "D"]
    for letter, choice in zip(letters, question["choices"]):
        print(f"  {letter}. {choice}")

    used_hint = False
    while True:
        answer = input("Chọn A/B/C/D hoặc H để xem gợi ý: ").strip().upper()
        if answer == "H":
            if not used_hint:
                print("Gợi ý:", question["hint"])
                used_hint = True
            else:
                print("Bạn đã dùng gợi ý cho câu này rồi.")
            continue
        if answer in letters:
            return answer, used_hint
        print("Lựa chọn không hợp lệ.")
```

---

## Bước 4: Viết hàm main()

### Giải thích kiến thức

**Hàm main()** là hàm chính, nơi chứa toàn bộ luồng chơi game. Tất cả các hàm khác được gọi từ đây.

**Toán tử ba ngôi (ternary)** dùng để gán giá trị theo điều kiện:

```python
# Thay vì if/else dài:
if used_hint:
    points = 8
else:
    points = 10

# Viết gọn bằng toán tử ba ngôi:
points = 8 if used_hint else 10
```

**len()** trả về số phần tử trong danh sách:

```python
fruits = ["apple", "banana"]
print(len(fruits))  # 2
```

### Viết hàm từng phần

**Phần 1: In tiêu đề và cốt truyện**

```python
def main():
    print("HỌC VIỆN CODEFIT - CHƯƠNG 2: THƯ VIỆN CÚ GIÀ")
    print("Nhiệm vụ: trả lời câu hỏi để giải mã Mảnh Bản Đồ 2.")
```

Giải thích:
- `def main():` - khai báo hàm main không có tham số
- 2 dòng print in tiêu đề game và nhiệm vụ

**Phần 2: Nhập tên học viên**

```python
    name = input("Tên học viên: ").strip() or "CodeFitter"
```

Giải thích:
- `input("Tên học viên: ")` - hỏi tên, chờ người dùng nhập
- `.strip()` - loại bỏ khoảng trắng thừa
- `or "CodeFitter"` - nếu người dùng bỏ trống (chuỗi rỗng `""` là False), dùng "CodeFitter" làm mặc định
- Ví dụ: nhập "Minh" → name = "Minh"; nhập "" → name = "CodeFitter"

**Phần 3: Khởi tạo biến đếm**

```python
    score = 0
    correct_count = 0
```

Giải thích:
- `score = 0` - điểm số ban đầu là 0
- `correct_count = 0` - số câu đúng ban đầu là 0

**Phần 4: Duyệt từng câu hỏi**

```python
    for question in QUESTIONS:
        answer, used_hint = ask_answer(question)
```

Giải thích:
- `for question in QUESTIONS:` - duyệt từng phần tử trong danh sách QUESTIONS
- Mỗi lần lặp, `question` là một dictionary (một câu hỏi)
- `ask_answer(question)` - gọi hàm đã viết ở Bước 3
- Hàm trả về `answer` (đáp án người chơi) và `used_hint` (có dùng gợi ý không)
- `answer, used_hint = ask_answer(...)` - nhận 2 giá trị trả về

**Phần 5: Kiểm tra đáp án đúng hay sai**

```python
        if answer == question["answer"]:
            points = 8 if used_hint else 10
            score += points
            correct_count += 1
            print(f"Đúng! Bạn nhận {points} điểm.")
        else:
            print(f"Sai rồi. Đáp án đúng là {question['answer']}.")
```

Giải thích:
- `if answer == question["answer"]:` - nếu đáp án người chơi trùng với đáp án đúng
  - `points = 8 if used_hint else 10` - nếu dùng gợi ý → 8 điểm, không dùng → 10 điểm
  - `score += points` - cộng điểm vào tổng điểm
  - `correct_count += 1` - tăng số câu đúng thêm 1
  - In thông báo đúng kèm số điểm nhận được
- `else:` - nếu sai
  - In thông báo sai và cho biết đáp án đúng

**Phần 6: In kết quả cuối game**

```python
    print("\n=== KẾT QUẢ ===")
    print(f"{name} trả lời đúng {correct_count}/{len(QUESTIONS)} câu.")
    print(f"Tổng điểm: {score}")
```

Giải thích:
- `print("\n=== KẾT QUẢ ===")` - in dòng phân cách kết quả
- `{name}` - chèn tên người chơi
- `{correct_count}` - số câu đúng
- `{len(QUESTIONS)}` - tổng số câu hỏi (5)
- `{score}` - tổng điểm

**Phần 7: Kiểm tra thắng/thua**

```python
    if correct_count >= 4:
        print("Cú Già trao cho bạn Mảnh Bản Đồ 2: biểu tượng Danh Sách.")
        print("Gợi ý chương sau: lời nguyền hang động chỉ bị phá khi bạn đoán đúng từ khóa.")
    else:
        print("Bạn cần ôn lại biến, kiểu dữ liệu, if và vòng lặp.")
```

Giải thích:
- `if correct_count >= 4:` - nếu đúng từ 4 câu trở lên → thắng
  - In thông báo nhận Mảnh Bản Đồ 2
  - Gợi ý sang game tiếp theo (Hang Động Từ Khóa)
- `else:` - nếu dưới 4 câu đúng → thua
  - In thông báo cần ôn lại kiến thức

### Hàm main() hoàn chỉnh

```python
def main():
    print("HỌC VIỆN CODEFIT - CHƯƠNG 2: THƯ VIỆN CÚ GIÀ")
    print("Nhiệm vụ: trả lời câu hỏi để giải mã Mảnh Bản Đồ 2.")
    name = input("Tên học viên: ").strip() or "CodeFitter"

    score = 0
    correct_count = 0
    for question in QUESTIONS:
        answer, used_hint = ask_answer(question)
        if answer == question["answer"]:
            points = 8 if used_hint else 10
            score += points
            correct_count += 1
            print(f"Đúng! Bạn nhận {points} điểm.")
        else:
            print(f"Sai rồi. Đáp án đúng là {question['answer']}.")

    print("\n=== KẾT QUẢ ===")
    print(f"{name} trả lời đúng {correct_count}/{len(QUESTIONS)} câu.")
    print(f"Tổng điểm: {score}")
    if correct_count >= 4:
        print("Cú Già trao cho bạn Mảnh Bản Đồ 2: biểu tượng Danh Sách.")
        print("Gợi ý chương sau: lời nguyền hang động chỉ bị phá khi bạn đoán đúng từ khóa.")
    else:
        print("Bạn cần ôn lại biến, kiểu dữ liệu, if và vòng lặp.")
```

---

## Bước 5: Thêm điểm bắt đầu chương trình

Sau hàm `main()`, thêm dòng:

```python
if __name__ == "__main__":
    main()
```

### Giải thích

```python
if __name__ == "__main__":
```

- `__name__` là một biến đặc biệt trong Python
- Khi chạy trực tiếp file này bằng lệnh `python game2_cu_gia_quiz.py`, biến `__name__` có giá trị `"__main__"`
- Khi import file này từ file khác, `__name__` có giá trị là tên file `"game2_cu_gia_quiz"`

Dòng này đảm bảo hàm `main()` chỉ chạy khi file được chạy trực tiếp, không chạy khi import.

---

## Bước 6: Ghép code hoàn chỉnh

Toàn bộ code ghép lại (thứ tự: QUESTIONS → ask_answer → main → điều kiện chạy):

```python
QUESTIONS = [
    {
        "question": "Trong Python, hàm nào dùng để in ra màn hình?",
        "choices": ["input()", "print()", "len()", "int()"],
        "answer": "B",
        "hint": "Bạn đã dùng nó để chào người chơi ở game 1.",
    },
    {
        "question": "Kiểu dữ liệu nào dùng cho số nguyên?",
        "choices": ["str", "float", "int", "bool"],
        "answer": "C",
        "hint": "Số lượt chơi, điểm số thường dùng kiểu này.",
    },
    {
        "question": "Câu lệnh nào kiểm tra điều kiện?",
        "choices": ["if", "for", "def", "import"],
        "answer": "A",
        "hint": "Nếu đúng thì làm việc này, nếu sai thì làm việc khác.",
    },
    {
        "question": "Vòng lặp nào thường dùng khi biết trước số lần lặp?",
        "choices": ["while", "for", "try", "return"],
        "answer": "B",
        "hint": "Game 1 dùng nó để lặp qua từng lượt đoán.",
    },
    {
        "question": "Danh sách trong Python được đặt trong cặp ký tự nào?",
        "choices": ["()", "{}", "[]", "<>"],
        "answer": "C",
        "hint": "Danh sách câu hỏi của game này dùng ký tự đó.",
    },
]


def ask_answer(question):
    print("\n" + question["question"])
    letters = ["A", "B", "C", "D"]
    for letter, choice in zip(letters, question["choices"]):
        print(f"  {letter}. {choice}")

    used_hint = False
    while True:
        answer = input("Chọn A/B/C/D hoặc H để xem gợi ý: ").strip().upper()
        if answer == "H":
            if not used_hint:
                print("Gợi ý:", question["hint"])
                used_hint = True
            else:
                print("Bạn đã dùng gợi ý cho câu này rồi.")
            continue
        if answer in letters:
            return answer, used_hint
        print("Lựa chọn không hợp lệ.")


def main():
    print("HỌC VIỆN CODEFIT - CHƯƠNG 2: THƯ VIỆN CÚ GIÀ")
    print("Nhiệm vụ: trả lời câu hỏi để giải mã Mảnh Bản Đồ 2.")
    name = input("Tên học viên: ").strip() or "CodeFitter"

    score = 0
    correct_count = 0
    for question in QUESTIONS:
        answer, used_hint = ask_answer(question)
        if answer == question["answer"]:
            points = 8 if used_hint else 10
            score += points
            correct_count += 1
            print(f"Đúng! Bạn nhận {points} điểm.")
        else:
            print(f"Sai rồi. Đáp án đúng là {question['answer']}.")

    print("\n=== KẾT QUẢ ===")
    print(f"{name} trả lời đúng {correct_count}/{len(QUESTIONS)} câu.")
    print(f"Tổng điểm: {score}")
    if correct_count >= 4:
        print("Cú Già trao cho bạn Mảnh Bản Đồ 2: biểu tượng Danh Sách.")
        print("Gợi ý chương sau: lời nguyền hang động chỉ bị phá khi bạn đoán đúng từ khóa.")
    else:
        print("Bạn cần ôn lại biến, kiểu dữ liệu, if và vòng lặp.")


if __name__ == "__main__":
    main()
```

Copy toàn bộ code trên vào file `game2_cu_gia_quiz.py`, lưu lại.

---

## Bước 7: Chạy game

### Kiểm tra cú pháp

```powershell
cd D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
python -m py_compile game2_cu_gia_quiz.py
```

Nếu không có thông báo lỗi nào, cú pháp hoàn toàn chính xác.

### Chạy game

```powershell
cd D:\FPTU_SUPPORT\CODEFIT\codefit-game\codefit-game-2
python game2_cu_gia_quiz.py
```

Game sẽ hiển thị tiêu đề, chờ nhập tên, rồi bắt đầu câu hỏi.

---

## Bước 8: Test game

Sau khi chạy được, hãy test các trường hợp sau:

### Test 1: Nhập đúng 5 câu (luồng thắng)

Nhập tên: `CodeFit`

Nhập đáp án lần lượt:

```
B
C
A
B
C
```

Kết quả mong muốn:

- Câu 1: Đúng! Nhận 10 điểm
- Câu 2: Đúng! Nhận 10 điểm
- Câu 3: Đúng! Nhận 10 điểm
- Câu 4: Đúng! Nhận 10 điểm
- Câu 5: Đúng! Nhận 10 điểm
- Tổng: 50 điểm, đúng 5/5
- Thắng: nhận Mảnh Bản Đồ 2

### Test 2: Dùng gợi ý rồi trả lời đúng

Nhập tên: `CodeFit`

Nhập:

```
H
B
H
C
A
B
C
```

Kết quả mong muốn:

- Câu 1: Hiện gợi ý → Đúng → Nhận 8 điểm
- Câu 2: Hiện gợi ý → Đúng → Nhận 8 điểm
- Câu 3: Không gợi ý → Đúng → Nhận 10 điểm
- Câu 4: Không gợi ý → Đúng → Nhận 10 điểm
- Câu 5: Không gợi ý → Đúng → Nhận 10 điểm
- Tổng: 46 điểm
- Thắng vẫn nhận Mảnh Bản Đồ 2

### Test 3: Nhập sai nhiều câu (luồng thua)

Nhập tên: `CodeFit`

Nhập:

```
A
A
A
A
A
```

Kết quả mong muốn:

- Chỉ đúng câu 3 (A = if)
- Tổng điểm: 10
- Thua: Game thông báo cần ôn lại

### Test 4: Nhập E (input không hợp lệ)

Nhập tên: `CodeFit`

Nhập:

```
E
B
C
A
B
C
```

Kết quả mong muốn:

- Khi nhập E: in "Lựa chọn không hợp lệ."
- Hỏi lại câu hiện tại (vẫn là câu 1)
- Sau đó nhập B → tiếp tục bình thường

### Test 5: Nhập số

Nhập tên: `CodeFit`

Nhập:

```
123
B
C
A
B
C
```

Kết quả mong muốn:

- Khi nhập 123: in "Lựa chọn không hợp lệ."
- Game hỏi lại câu hiện tại

### Test 6: Nhập khoảng trắng

Nhập tên: `CodeFit`

Nhập:

```

B
C
A
B
C
```

Kết quả mong muốn:

- Nhận Enter trắng → `.strip()` → chuỗi rỗng → không hợp lệ
- Game in "Lựa chọn không hợp lệ."

### Test 7: Nhập h chữ thường

Nhập tên: `CodeFit`

Nhập:

```
h
B
C
A
B
C
```

Kết quả mong muốn:

- Game hiểu `h` → `.upper()` → `H`
- Hiện gợi ý câu 1
- Câu đó nhận 8 điểm

### Test 8: Nhập H nhiều lần cho cùng một câu

Nhập tên: `CodeFit`

Nhập:

```
H
H
B
C
A
B
C
```

Kết quả mong muốn:

- Lần 1 nhập H: hiện gợi ý
- Lần 2 nhập H: in "Bạn đã dùng gợi ý cho câu này rồi."
- Câu 1 vẫn chỉ nhận 8 điểm

---

## Tổng kết hướng dẫn

Sau khi hoàn thành tất cả 8 bước, bạn đã:

1. Tạo được file `game2_cu_gia_quiz.py`
2. Hiểu cách dùng **list** và **dictionary**
3. Hiểu cách viết **hàm** có tham số và giá trị trả về
4. Hiểu cách dùng **vòng lặp for** để duyệt danh sách
5. Hiểu cách dùng **vòng lặp while True** để yêu cầu nhập lại
6. Hiểu cách dùng **.strip()** và **.upper()** để chuẩn hóa input
7. Hiểu cách **tính điểm** theo điều kiện
8. Hiểu cách dùng **if/else** để kiểm tra thắng/thua
9. Hiểu cách dùng **__name__ == "__main__"** để chạy chương trình

Chúc bạn học Python vui vẻ!
