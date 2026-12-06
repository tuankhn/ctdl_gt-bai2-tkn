"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """List MỚI các sự kiện theo thứ tự mới nhất trước (events xếp từ cũ tới mới); không sửa events.

    Ý tưởng (Giải pháp 1 - chèn vào đầu danh sách):
        Duyệt lần lượt từng sự kiện từ cũ tới mới và chèn vào vị trí 0 của danh sách kết quả.
        Mỗi lần chèn vào đầu phải dịch toàn bộ các tham chiếu hiện có sang phải 1 vị trí.

    Độ phức tạp:
        - Thời gian: O(n^2) (tổng số lần dịch tham chiếu là n * (n - 1) / 2).
        - Bộ nhớ phụ: O(n) cho danh sách kết quả mới.
    """
    result = []
    for event in events:
        result.insert(0, event)
    return result


def latest_first_v2(events):
    """Cùng kết quả với latest_first_v1, cài theo giải pháp thứ hai.

    Ý tưởng (Giải pháp 2 - duyệt ngược chỉ số và thêm vào cuối):
        Duyệt chỉ số từ cuối danh sách gốc (len(events) - 1) lùi về 0 và dùng append()
        để thêm vào cuối danh sách kết quả mới, tránh hoàn toàn việc dịch phần tử.

    Độ phức tạp:
        - Thời gian: O(n) (mỗi phép append có chi phí khấu hao O(1)).
        - Bộ nhớ phụ: O(n) cho danh sách kết quả mới.
    """
    result = []
    for index in range(len(events) - 1, -1, -1):
        result.append(events[index])
    return result


def recent_message(events, k):
    """Dòng hiển thị k sự kiện mới nhất, dùng giải pháp đã chọn (latest_first_v2).

    Ý tưởng:
        Kiểm tra các bẫy dữ liệu (k <= 0, nhật ký rỗng), sau đó đảo toàn bộ danh sách
        bằng latest_first_v2 (O(n)) và lấy tối đa k sự kiện đầu tiên để định dạng chuỗi.

    Độ phức tạp:
        - Thời gian: O(n) với n = len(events).
        - Bộ nhớ phụ: O(n) cho danh sách kết quả đảo ngược.
    """
    if k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."
    if not events:
        return "Chưa có hoạt động nào."

    ordered_events = latest_first_v2(events)
    selected_events = ordered_events[:k]
    summary = ", ".join(str(event) for event in selected_events)
    return f"{len(selected_events)} hoạt động gần nhất: {summary}"


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])
