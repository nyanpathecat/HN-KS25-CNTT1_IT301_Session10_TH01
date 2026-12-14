# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

Trạng thái ban đầu: tin nhắn `Chào anh Hùng`, ngăn xếp hoàn tác và làm lại đều rỗng sau khi nạp ba từ đầu.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem tin nhắn | số `1` | `Tin nhắn: Chào anh Hùng` | — |
| 2. Gõ một từ | số `2`, rồi một chuỗi từ | (in `Từ: `) `Tin nhắn: <nội dung mới>` | Từ rỗng hoặc toàn khoảng trắng, có khoảng trắng bên trong, dài hơn 20 ký tự: `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| 3. Xóa từ cuối | số `3` | `Đã xóa "<từ>". Tin nhắn: <nội dung mới>` | Tin nhắn trống: `Lỗi: Tin nhắn đang trống` |
| 4. Hoàn tác | số `4` | `Đã hoàn tác (<gõ\|xóa> "<từ>"). Tin nhắn: <nội dung mới>` | Hết thao tác: `Lỗi: Không có thao tác để hoàn tác` (Bẫy 3) |
| 5. Làm lại | số `5` | `Đã làm lại (<gõ\|xóa> "<từ>"). Tin nhắn: <nội dung mới>` | Hết thao tác chờ: `Lỗi: Không có thao tác để làm lại` (Bẫy 2) |
| 6. Thoát | số `6` | `Đã lưu bản nháp. Tạm biệt!` | — |
| Menu sai | chuỗi khác `1`..`6`, hoặc rỗng | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Chi tiết các bẫy:

| Bẫy | Nhập | Kết quả |
|---|---|---|
| 1 — Hoàn tác một lần xóa | `Chào anh`, đã xóa `Hùng`, chọn `4` | Từ `Hùng` quay lại **cuối** tin nhắn: `Đã hoàn tác (xóa "Hùng"). Tin nhắn: Chào anh Hùng` |
| 2 — Thao tác mới sau khi hoàn tác | hoàn tác rồi gõ `ơi`, chọn `5` | Ngăn xếp làm lại đã bị xóa sạch: `Lỗi: Không có thao tác để làm lại` |
| 3 — Hoàn tác hết | hoàn tác đến khi hết từ, chọn `4` | `Tin nhắn: (trống)`, rồi `Lỗi: Không có thao tác để hoàn tác` |
| 4 — `peek` không lấy ra | `peek()` hai lần | Hai lần trả cùng một phần tử, `size()` không đổi (chỉ đọc `_items[-1]`) |
| 5 — Nhập sai | `""`, `"   "`, `"hai từ"`, 21 ký tự, xóa khi trống, menu `x` | In `Lỗi: ...` hoặc `Lựa chọn không hợp lệ...`; chương trình chạy tiếp |

Hàm nghiệp vụ không gọi `input()`, `print()`: chúng trả về từ hoặc thao tác, hoặc báo `ValueError`; `main.py` in thông báo.

## 2. Luồng chương trình

```
main():
    draft = Draft()
    với mỗi từ trong ("Chào", "anh", "Hùng"): type_word(draft, từ)
    lặp mãi:
        show_menu()
        choice = đọc dòng, bỏ khoảng trắng hai đầu
        nếu choice == "1": in "Tin nhắn: " + draft.text()
        nếu choice == "2": đọc từ; type_word; in "Tin nhắn: ..."   (ValueError -> in "Lỗi: ...")
        nếu choice == "3": delete_word; in "Đã xóa \"...\". Tin nhắn: ..."
        nếu choice == "4": undo; in "Đã hoàn tác (<loại> \"...\"). Tin nhắn: ..."
        nếu choice == "5": redo; in "Đã làm lại (<loại> \"...\"). Tin nhắn: ..."
        nếu choice == "6": in "Đã lưu bản nháp. Tạm biệt!"; dừng
        ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
```

Luồng của một thao tác ghi:

```
type_word(draft, text):
    word = text.strip()
    nếu word rỗng hoặc dài ngoài 1..20 hoặc còn khoảng trắng: báo ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")
    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))
    draft.redo_stack = ArrayStack()          # xóa ngăn xếp làm lại
    trả về word
```

`delete_word` làm ngược lại (`words.pop()`, ghi `("xóa", từ)`), báo `ValueError("Tin nhắn đang trống")` khi rỗng.

```
undo(draft):
    nếu undo_stack rỗng: báo ValueError("Không có thao tác để hoàn tác")
    action = undo_stack.pop()
    nếu action là ("gõ", từ): words.pop()  ngược lại: words.append(từ)
    redo_stack.push(action); trả về action

redo(draft):
    nếu redo_stack rỗng: báo ValueError("Không có thao tác để làm lại")
    action = redo_stack.pop()
    nếu action là ("gõ", từ): words.append(từ)  ngược lại: words.pop()
    undo_stack.push(action); trả về action
```

## 3. Hai ngăn xếp sau từng thao tác

Màn hình mẫu (đáy -> đỉnh; ngăn xếp ghi từ cũ đến mới):

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo (nạp 3 từ) | `Chào anh Hùng` | `gõ Chào`, `gõ anh`, `gõ Hùng` | (rỗng) |
| 1. Xem tin nhắn | `Chào anh Hùng` | `gõ Chào`, `gõ anh`, `gõ Hùng` | (rỗng) |
| 3. Xóa từ cuối | `Chào anh` | `gõ Chào`, `gõ anh`, `gõ Hùng`, `xóa Hùng` | (rỗng) |
| 2. Gõ `Lan` | `Chào anh Lan` | `gõ Chào`, `gõ anh`, `gõ Hùng`, `xóa Hùng`, `gõ Lan` | (rỗng) |
| 4. Hoàn tác (gõ `Lan`) | `Chào anh` | `gõ Chào`, `gõ anh`, `gõ Hùng`, `xóa Hùng` | `gõ Lan` |
| 4. Hoàn tác (xóa `Hùng`) | `Chào anh Hùng` | `gõ Chào`, `gõ anh`, `gõ Hùng` | `gõ Lan`, `xóa Hùng` |
| 5. Làm lại (xóa `Hùng`) | `Chào anh` | `gõ Chào`, `gõ anh`, `gõ Hùng`, `xóa Hùng` | `gõ Lan` |
| 5. Làm lại (gõ `Lan`) | `Chào anh Lan` | `gõ Chào`, `gõ anh`, `gõ Hùng`, `xóa Hùng`, `gõ Lan` | (rỗng) |
| 2. Gõ `ơi` (thao tác mới) | `Chào anh Lan ơi` | `gõ Chào`, `gõ anh`, `gõ Hùng`, `xóa Hùng`, `gõ Lan`, `gõ ơi` | (rỗng) — bị xóa sạch (Bẫy 2) |
| 5. Làm lại | `Chào anh Lan ơi` | không đổi | (rỗng) — `Lỗi: Không có thao tác để làm lại` |

Sau đó chọn `4` nhiều lần: gỡ dần `gõ ơi`, `gõ Lan`, `xóa Hùng`, `gõ Hùng`, `gõ anh`, `gõ Chào` sang ngăn xếp làm lại; tin nhắn về `(trống)`, hoàn tác tiếp báo `Lỗi: Không có thao tác để hoàn tác` (Bẫy 3).

## 4. Đỉnh ở cuối hay ở đầu list

Đỉnh ở **cuối** list (`_items[-1]`):

- `push` = `append`: O(1) khấu hao.
- `pop` / `peek` = `pop()` / `[-1]`: O(1).
- Thao tác chèn, xóa ở cuối không phải dời phần tử nào.

Đỉnh ở **đầu** list:

- `push` = `insert(0, v)`: O(n), phải dời toàn bộ n phần tử.
- `pop` = `pop(0)`: O(n), cũng phải dời toàn bộ.
- `peek` = `[0]`: O(1), nhưng hai thao tác chính đều tuyến tính.

Vì vậy đỉnh ở cuối list cho cả ba thao tác O(1); đỉnh ở đầu list làm mỗi lần gõ, xóa, hoàn tác thành O(n), với n = số thao tác đã làm — chậm dần khi người dùng gõ nhiều.
