"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def show_action_result(prefix, action, draft):
    """In kết quả một thao tác hoàn tác hoặc làm lại: tiền tố, thao tác, tin nhắn."""
    kind, word = action
    print(f'{prefix} ({kind} "{word}"). Tin nhắn: {draft.text()}')


def read_choice():
    """Đọc lựa chọn menu; trả về chuỗi đã bỏ khoảng trắng hai đầu."""
    return input("Chọn chức năng (1-6): ").strip()


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    draft = Draft()
    # Tin nhắn ban đầu: Chào anh Hùng.
    for word in ("Chào", "anh", "Hùng"):
        type_word(draft, word)

    while True:
        show_menu()
        try:
            choice = read_choice()
        except EOFError:
            # Hết dữ liệu nhập thì thoát như chức năng 6.
            print()
            print("Đã lưu bản nháp. Tạm biệt!")
            return

        if choice == "1":
            print(f"Tin nhắn: {draft.text()}")
        elif choice == "2":
            print("Từ: ", end="")
            try:
                word_text = input()
            except EOFError:
                word_text = ""
            try:
                type_word(draft, word_text)
                print(f"Tin nhắn: {draft.text()}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                action = undo(draft)
                show_action_result("Đã hoàn tác", action, draft)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            try:
                action = redo(draft)
                show_action_result("Đã làm lại", action, draft)
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Đã lưu bản nháp. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
