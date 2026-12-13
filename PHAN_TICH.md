# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá khuyến mãi | Chọn `1` (`str`) | Dòng `Công thức: <công thức hiện tại>` và 3 dòng `<mã> \| <tên> \| <giá gốc> -> <giá khuyến mãi>` | Công thức mặc định `gia` luôn hợp lệ; mọi công thức đã lưu đều đã qua kiểm tra ở chức năng 2 |
| 2. Đổi công thức | Chọn `2` (`str`), nhập công thức (`str`) | Chuẩn hóa khoảng trắng và in `Đã áp dụng: <công thức>` | Bẫy 2, 3 (trống, thiếu/thừa toán hạng, phần lạ như `%`, `-5`): `Lỗi: Biểu thức không hợp lệ`<br>Bẫy 4 (chia 0): `Lỗi: Không chia được cho 0`<br>Bẫy 5 (ra giá âm ở SP đầu tiên): `Lỗi: Giá sau khuyến mãi của <mã> bị âm`<br>Mọi trường hợp lỗi đều giữ nguyên công thức cũ |
| 3. Thử công thức với một giá | Chọn `3` (`str`), chọn giải pháp `1` hoặc `2` (`str`), công thức (`str`), giá gốc (`str` số nguyên không âm) | `Kết quả: <giá trị>đ` (vd `501đ`); đảm bảo đúng thứ tự toán hạng (`5 3 -` = `2`, `10 3 /` = `3`) | Bẫy 5 (menu phụ không phải `1`/`2`): `Lựa chọn không hợp lệ.` và quay về menu chính<br>Bẫy 5 (giá gốc không phải số nguyên không âm): `Lỗi: Giá gốc phải là số nguyên không âm`<br>Bẫy 2, 3: `Lỗi: Biểu thức không hợp lệ`<br>Bẫy 4 (`1 0 / +` -> `Không chia được cho 0`; `1 + 0 /` -> `Biểu thức không hợp lệ`): `Lỗi: <thông báo>` |
| 4. Đo so sánh hai giải pháp | Chọn `4` (`str`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 1000, 2000, 4000` | Không nhập thêm dữ liệu từ người dùng |
| 5. Thoát | Chọn `5` (`str`) | `Đã lưu công thức. Tạm biệt!` và kết thúc chương trình | — |
| Nhập sai ở menu chính | Chuỗi khác `1..5` (`str`) | — | Bẫy 5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu |

## 2. Luồng chương trình

```text
Khởi tạo shop = Shop() (3 sản phẩm, formula = "gia")
Lặp vô hạn:
    In menu chính (1..5)
    Đọc choice
    Nếu choice == "1":
        In "Công thức: " + shop.formula
        Với mỗi (mã, tên, giá_gốc, giá_km) trong promo_prices(shop):
            In "<mã> | <tên> | <money(giá_gốc)> -> <money(giá_km)>"
    Nếu choice == "2":
        Đọc text
        Thử:
            applied = set_formula(shop, text)
            In "Đã áp dụng: " + applied
        Nếu ValueError as err:
            In "Lỗi: " + err
    Nếu choice == "3":
        In menu phụ (1. Giải pháp 1, 2. Giải pháp 2)
        Đọc sub
        Nếu sub không thuộc ("1", "2"):
            In "Lựa chọn không hợp lệ."
            Tiếp tục vòng lặp chính
        Đọc text, price_text
        Nếu price_text không phải số nguyên không âm:
            In "Lỗi: Giá gốc phải là số nguyên không âm"
            Tiếp tục vòng lặp chính
        Gọi eval_v1 hoặc eval_v2 theo sub; nếu lỗi in "Lỗi: " + err, ngược lại in "Kết quả: " + money(res)
    Nếu choice == "4":
        rows = benchmark((1000, 2000, 4000))
        In tiêu đề bảng và từng dòng "<n> | <ms_1:.1f> | <ms_2:.1f>"
    Nếu choice == "5":
        In "Đã lưu công thức. Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Hai giải pháp

### Giải pháp 1 (`eval_v1` — Quét và rút gọn trực tiếp trên danh sách)

- **Ý tưởng**: Chuyển công thức thành danh sách `tokens` (`int` cho số/`gia`, `str` cho toán tử). Trong mỗi vòng lặp khi `len(tokens) > 1`, tìm toán tử đầu tiên từ trái sang phải tại vị trí `i`. Nếu không có toán tử hoặc `i < 2` thì báo `Biểu thức không hợp lệ`. Tính `apply(tokens[i], tokens[i - 2], tokens[i - 1])` rồi ghép lại danh sách mới `tokens[:i - 2] + [res] + tokens[i + 1:]`. Cuối cùng nếu phần tử duy nhất còn lại là toán tử thì báo `Biểu thức không hợp lệ`, ngược lại trả về kết quả.
- **Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`**:
  - Ban đầu: `[1000, 3, "+", 2, "*", 1, "-", 4, "/"]`
  - Bước 1: toán tử đầu tiên `"+"` tại `i = 2` -> `1000 + 3 = 1003` -> `[1003, 2, "*", 1, "-", 4, "/"]`
  - Bước 2: toán tử đầu tiên `"*"` tại `i = 2` -> `1003 * 2 = 2006` -> `[2006, 1, "-", 4, "/"]`
  - Bước 3: toán tử đầu tiên `"-"` tại `i = 2` -> `2006 - 1 = 2005` -> `[2005, 4, "/"]`
  - Bước 4: toán tử đầu tiên `"/"` tại `i = 2` -> `2005 // 4 = 501` -> `[501]`
  - Kết quả: `501`.
- **Mã giả**:

```text
tokens = to_tokens(text, price)
while len(tokens) > 1:
    tìm chỉ số op_idx đầu tiên sao cho tokens[op_idx] là toán tử
    if không tìm thấy hoặc op_idx < 2:
        raise ValueError(INVALID)
    res = apply(tokens[op_idx], tokens[op_idx - 2], tokens[op_idx - 1])
    tokens = tokens[:op_idx - 2] + [res] + tokens[op_idx + 1:]
if tokens[0] là toán tử:
    raise ValueError(INVALID)
return tokens[0]
```

- **Độ phức tạp (theo $n$ phần của công thức)**: Với $k = \frac{n - 1}{2}$ toán tử, ở bước thứ $j$, danh sách còn $n - 2(j - 1)$ phần tử. Ở trường hợp cộng dồn trái (như `gia 1 + 1 + ...`), ta duyệt khoảng $3$ phần tử đầu nhưng **chép lại** toàn bộ phần còn lại của danh sách khi cắt lát (`tokens[:op_idx - 2] + [res] + tokens[op_idx + 1:]`), tổng số phần tử bị chép là $\sum_{j=1}^{k} (n - 2j) = \Theta(n^2)$. Với công thức lồng phải (toán tử dồn cuối), cả số phần tử bị duyệt lẫn bị chép đều là $\Theta(n^2)$.

### Giải pháp 2 (`eval_v2` — Dùng ngăn xếp / stack một lượt)

- **Ý tưởng**: Chuyển công thức thành danh sách `tokens` một lần, dùng một ngăn xếp `stack` rỗng. Duyệt từng `tok` từ trái sang phải: nếu là số thì `push` (`append`) vào `stack`; nếu là toán tử thì kiểm tra `len(stack) >= 2` (thiếu thì báo `Biểu thức không hợp lệ`), `pop` hai lần để lấy `b` rồi `a` (đúng thứ tự `a op b`), tính `apply(tok, a, b)` và `push` kết quả trở lại `stack`. Sau vòng lặp, nếu `len(stack) != 1` thì báo `Biểu thức không hợp lệ`, ngược lại trả về `stack[0]`.
- **Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`**:
  - `1000` -> `stack = [1000]`
  - `3` -> `stack = [1000, 3]`
  - `+` -> `b = 3, a = 1000`, `1000 + 3 = 1003` -> `stack = [1003]`
  - `2` -> `stack = [1003, 2]`
  - `*` -> `b = 2, a = 1003`, `1003 * 2 = 2006` -> `stack = [2006]`
  - `1` -> `stack = [2006, 1]`
  - `-` -> `b = 1, a = 2006`, `2006 - 1 = 2005` -> `stack = [2005]`
  - `4` -> `stack = [2005, 4]`
  - `/` -> `b = 4, a = 2005`, `2005 // 4 = 501` -> `stack = [501]`
  - Kết quả: `501`.
- **Mã giả**:

```text
tokens = to_tokens(text, price)
stack = []
for tok in tokens:
    if tok là toán tử:
        if len(stack) < 2:
            raise ValueError(INVALID)
        b = stack.pop()
        a = stack.pop()
        stack.append(apply(tok, a, b))
    else:
        stack.append(tok)
if len(stack) != 1:
    raise ValueError(INVALID)
return stack[0]
```

- **Độ phức tạp (theo $n$ phần của công thức)**: Duyệt đúng $n$ phần tử một lần duy nhất; mỗi phần tử vào và ra `stack` tối đa $1$ lần trong thời gian $O(1)$ (không cắt lát hay chép lại danh sách). Tổng số thao tác là $\Theta(n)$.

## 4. So sánh

| Tiêu chí | Giải pháp 1 (`eval_v1`) | Giải pháp 2 (`eval_v2`) |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ — với `n = 4000`: `28.3 ms` | $O(n)$ — với `n = 4000`: `0.8 ms` (nhanh hơn ~35 lần; `200.001` phần dưới 1 giây) |
| Bộ nhớ phụ | $O(n)$ cho danh sách `tokens` và tạo danh sách mới mỗi bước cắt lát | $O(n)$ cho `tokens` và `stack` (tối đa $\frac{n + 1}{2}$ phần tử trong `stack`) |
| Độ dễ đọc | Trực quan theo kiểu "tính dần biểu thức", nhưng phải xử lý chỉ số cắt lát và kiểm tra biên `op_idx < 2` | Rất gọn, rõ ràng theo đúng mô hình biểu thức hậu tố (RPN) kinh điển |
| Dễ bảo trì | Dễ sai lệch chỉ số khi mở rộng toán tử 1 ngôi hoặc thay đổi cấu trúc | Dễ mở rộng (thêm toán tử mới, hàm 1 ngôi, biên dịch trước) mà không đụng logic chỉ số |
| Phù hợp công thức dài | Kém — thời gian tăng bậc hai khi ghép nhiều chương trình khuyến mãi | Rất phù hợp — thời gian tăng tuyến tính, đáp ứng tốt công thức hàng trăm nghìn phần tử |

Phiên bản Python, máy đo: Python 3.14.5 trên macOS.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 2.0 | 0.2 |
| 2.000 | 7.5 | 0.4 |
| 4.000 | 28.3 | 0.8 |

Lựa chọn và lý do: Chọn **Giải pháp 2 (`eval_v2`)** làm giải pháp chính cho hệ thống (`set_formula`, `promo_prices`) vì cho kết quả và thông báo lỗi giống hệt Giải pháp 1 nhưng đạt độ phức tạp $O(n)$, xử lý công thức 200.001 phần tử trong chưa tới 1 giây và dễ đọc, dễ bảo trì khi nghiệp vụ Haravan mở rộng.
