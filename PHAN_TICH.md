# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` | `events: list` — danh sách các sự kiện (thường là `list[str]`) xếp từ cũ tới mới. | `list` mới chứa toàn bộ phần tử của `events` theo thứ tự ngược lại (mới nhất trước), không làm thay đổi `events`. | - Bẫy 1 (`events == []` hoặc 1 phần tử): trả về `[]` (list mới khác tham chiếu) hoặc `[events[0]]` (list mới).<br>- Bẫy 4: không sửa `events`, luôn trả về đối tượng `list` mới (`result is not events`).<br>- Bẫy 5 (200.000 phần tử): vẫn cho kết quả đúng trên dữ liệu nhỏ; dữ liệu lớn quá chậm nên không dùng trong `recent_message`. |
| `latest_first_v2(events)` | `events: list` — danh sách các sự kiện xếp từ cũ tới mới. | `list` mới chứa toàn bộ phần tử của `events` theo thứ tự mới nhất trước, cùng kết quả với `latest_first_v1`, không sửa `events`. | - Bẫy 1 (`events == []` hoặc 1 phần tử): trả về `[]` hoặc `[events[0]]` (đều là list mới).<br>- Bẫy 4: giữ nguyên `events`, luôn trả về `list` mới.<br>- Bẫy 5 (200.000 phần tử): chạy trong vài mili-giây, đáp ứng yêu cầu dưới 1 giây. |
| `recent_message(events, k)` | `events: list` — nhật ký sự kiện từ cũ tới mới;<br>`k: int` — số lượng sự kiện mới nhất cần hiển thị. | `str` dạng `"{m} hoạt động gần nhất: {sự_kiện_1}, {sự_kiện_2}, ..."` với `m = min(k, len(events))` và các sự kiện lấy theo thứ tự mới nhất trước. | - Bẫy 1 (`events == []` và `k > 0`): `"Chưa có hoạt động nào."`; nếu có 1 sự kiện: `"1 hoạt động gần nhất: <sự kiện>"`.<br>- Bẫy 2 (`k > len(events)`): hiện toàn bộ sự kiện, số đếm đúng bằng `len(events)`.<br>- Bẫy 3 (`k <= 0`): `"Số sự kiện cần hiện phải lớn hơn 0."`.<br>- Bẫy 4: không sửa `events`.<br>- Bẫy 5 (`len(events) = 200.000`): hoàn thành trong dưới 1 giây. |

## 2. Giải pháp 1

**Ý tưởng:**
Khởi tạo một danh sách kết quả rỗng `result`, sau đó duyệt tuần tự từng sự kiện trong `events` từ đầu tới cuối (từ cũ tới mới). Với mỗi sự kiện, chèn nó vào vị trí đầu tiên (chỉ số `0`) của `result` bằng `insert(0, event)`. Do phần tử mới hơn luôn được đẩy lên đầu, sau khi duyệt hết `events`, `result` sẽ có thứ tự từ mới nhất đến cũ nhất mà không làm thay đổi `events`.

**Minh họa trên ví dụ ở mục 1:**
Đầu vào: `events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`

- Khởi tạo: `result = []`
- Bước 1 (chèn `"Đặt GrabBike"` vào chỉ số `0`, dịch `0` tham chiếu): `["Đặt GrabBike"]`
- Bước 2 (chèn `"Thanh toán 25.000đ"` vào chỉ số `0`, dịch `1` tham chiếu): `["Thanh toán 25.000đ", "Đặt GrabBike"]`
- Bước 3 (chèn `"Đánh giá 5 sao"` vào chỉ số `0`, dịch `2` tham chiếu): `["Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]`
- Bước 4 (chèn `"Đặt GrabFood"` vào chỉ số `0`, dịch `3` tham chiếu): `["Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]`
- Bước 5 (chèn `"Nhận ưu đãi"` vào chỉ số `0`, dịch `4` tham chiếu): `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]`

Tổng số tham chiếu phải dịch: `0 + 1 + 2 + 3 + 4 = 10`.

**Mã giả:**
```text
HÀM latest_first_v1(events):
    result <- []
    VỚI MỖI event TRONG events:
        chèn event vào vị trí 0 của result   // dịch len(result) tham chiếu sang phải
    TRẢ VỀ result
```

## 3. Giải pháp 2

**Ý tưởng:**
Khởi tạo danh sách kết quả rỗng `result`, sau đó dùng vòng lặp duyệt chỉ số ngược từ cuối danh sách gốc (`len(events) - 1`) lùi dần về `0`. Tại mỗi chỉ số, truy cập trực tiếp `events[index]` trong thời gian O(1) và thêm vào cuối `result` bằng `append()`. Vì chỉ thêm vào cuối mảng động nên không phải dịch chuyển các tham chiếu đứng trước, đồng thời vẫn giữ nguyên danh sách `events` ban đầu.

**Minh họa trên ví dụ ở mục 1:**
Đầu vào: `events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`

- Khởi tạo: `result = []`
- Bước 1 (`index = 4`, thêm `"Nhận ưu đãi"` vào cuối, dịch `0` tham chiếu): `["Nhận ưu đãi"]`
- Bước 2 (`index = 3`, thêm `"Đặt GrabFood"` vào cuối, dịch `0` tham chiếu): `["Nhận ưu đãi", "Đặt GrabFood"]`
- Bước 3 (`index = 2`, thêm `"Đánh giá 5 sao"` vào cuối, dịch `0` tham chiếu): `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao"]`
- Bước 4 (`index = 1`, thêm `"Thanh toán 25.000đ"` vào cuối, dịch `0` tham chiếu): `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ"]`
- Bước 5 (`index = 0`, thêm `"Đặt GrabBike"` vào cuối, dịch `0` tham chiếu): `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]`

Tổng số tham chiếu phải dịch do chèn: `0` (thực hiện đúng `5` phép `append`).

**Mã giả:**
```text
HÀM latest_first_v2(events):
    result <- []
    CHO index CHẠY TỪ len(events) - 1 GIẢM VỀ 0 (bước -1):
        thêm events[index] vào cuối result   // chi phí khấu hao O(1), không dịch phần tử
    TRẢ VỀ result
```

## 4. Đo thời gian và số thao tác

Đo thời gian thực thi bằng mô-đun `timeit` (`number=1` cho GP1, trung bình `number=10` cho GP2). Biến đếm thao tác:
- **GP1**: đếm tổng số tham chiếu phải dịch sang phải khi gọi `insert(0, event)` (`shifts += len(result)`), đúng bằng $n(n - 1)/2$.
- **GP2**: đếm số phép thêm phần tử vào cuối (`appends += 1`), đúng bằng $n$ (số tham chiếu phải dịch do chèn đầu bằng `0`).

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 (lần dịch) | Số thao tác GP2 (phép append / lần dịch) |
|---|---|---|---|---|
| 25.000 | 0.043564 | 0.000431 | 312.487.500 | 25.000 / 0 |
| 50.000 | 0.187441 | 0.000863 | 1.249.975.000 | 50.000 / 0 |
| 100.000 | 0.759540 | 0.001720 | 4.999.950.000 | 100.000 / 0 |

**Phiên bản Python và máy đo:**
- Python: `3.14.5`
- Hệ điều hành: `macOS 26.6.2 (arm64)`
- Phần cứng: `Apple M3`, RAM `16 GB`

**Nhận xét số đo:** Khi kích thước dữ liệu tăng gấp đôi (25.000 → 50.000 → 100.000), thời gian của Giải pháp 1 tăng khoảng **4 lần** mỗi nấc (đặc trưng của $O(n^2)$), còn thời gian của Giải pháp 2 chỉ tăng **2 lần** mỗi nấc (đặc trưng của $O(n)$). Ở mức 100.000 sự kiện, GP2 nhanh hơn GP1 khoảng **440 lần**; khi lên 200.000 sự kiện, GP1 sẽ tốn khoảng ~3 giây (vượt ngưỡng 1 giây), trong khi GP2 chỉ mất khoảng ~3,5 mili-giây.

## 5. So sánh

| Tiêu chí | Giải pháp 1 (`insert(0, event)`) | Giải pháp 2 (duyệt ngược + `append`) |
|---|---|---|
| Thời gian (Big-O) | $O(n^2)$ — mỗi lần chèn đầu dịch $i$ phần tử, tổng $\frac{n(n-1)}{2}$ | $O(n)$ — duyệt ngược 1 lượt, mỗi `append` tốn $O(1)$ khấu hao |
| Bộ nhớ phụ (Big-O) | $O(n)$ — lưu danh sách kết quả mới | $O(n)$ — lưu danh sách kết quả mới |
| Kết quả đo | 0.044s (25k) → 0.187s (50k) → 0.760s (100k); tăng bậc hai, vượt 1s ở 200k | 0.00043s (25k) → 0.00086s (50k) → 0.00172s (100k); tăng tuyến tính, ~0.0035s ở 200k |
| Dễ đọc, dễ bảo trì | Ngắn gọn, dễ hiểu ý đồ, nhưng ẩn chứa bẫy hiệu năng của `insert(0, ...)` trên `list` | Rõ ràng, tường minh cách duyệt ngược chỉ số, dễ bảo trì và không có chi phí ẩn |
| Phù hợp với bối cảnh | Không phù hợp: tài khoản doanh nghiệp có tới 200.000 sự kiện, làm đơ/chậm màn hình quá giới hạn 1 giây | Rất phù hợp: đáp ứng dư dả ngưỡng 1 giây cho 200.000 sự kiện, vẫn giữ nguyên nhật ký gốc cho đối soát |

**Giải pháp được chọn và lý do:**
Chọn **Giải pháp 2 (`latest_first_v2`)** cho hàm `recent_message`.
Dựa trên bảng so sánh:
1. Cả hai giải pháp cùng tốn bộ nhớ phụ $O(n)$ và đều giữ nguyên danh sách gốc `events`, nhưng Giải pháp 2 có độ phức tạp thời gian $O(n)$ thay vì $O(n^2)$ như Giải pháp 1.
2. Kết quả đo thực tế cho thấy tại 100.000 sự kiện, Giải pháp 2 chỉ tốn `0.001720` giây (nhanh hơn Giải pháp 1 hơn 440 lần) và chỉ tăng tuyến tính, nên với 200.000 sự kiện của tài khoản doanh nghiệp vẫn hoàn thành trong vài mili-giây — đảm bảo chắc chắn yêu cầu mở màn hình dưới 1 giây.
3. Mã nguồn của Giải pháp 2 đơn giản, dễ đọc, dễ bảo trì và tránh hoàn toàn chi phí dịch chuyển hàng tỷ tham chiếu của `list.insert(0, ...)`.

## 6. Chạy tay

Chạy tay với nhật ký đầu vào `events = ["A", "B", "C", "D"]`:

| Bước | Giải pháp 1 (`insert(0, event)`) | Giải pháp 2 (duyệt ngược + `append`) |
|---|---|---|
| Khởi tạo | `result = []` (dịch: 0) | `result = []` (dịch: 0) |
| Bước 1 | Đọc `"A"`, chèn vào đầu → `["A"]` (dịch: 0) | `index = 3`, thêm `"D"` vào cuối → `["D"]` (dịch: 0) |
| Bước 2 | Đọc `"B"`, chèn vào đầu → `["B", "A"]` (dịch: 1) | `index = 2`, thêm `"C"` vào cuối → `["D", "C"]` (dịch: 0) |
| Bước 3 | Đọc `"C"`, chèn vào đầu → `["C", "B", "A"]` (dịch: 2) | `index = 1`, thêm `"B"` vào cuối → `["D", "C", "B"]` (dịch: 0) |
| Bước 4 | Đọc `"D"`, chèn vào đầu → `["D", "C", "B", "A"]` (dịch: 3) | `index = 0`, thêm `"A"` vào cuối → `["D", "C", "B", "A"]` (dịch: 0) |

Số tham chiếu phải dịch: giải pháp 1 là `0 + 1 + 2 + 3 = 6` lần, giải pháp 2 là `0` lần.
