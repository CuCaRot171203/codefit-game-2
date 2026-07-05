# -*- coding: utf-8 -*-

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
