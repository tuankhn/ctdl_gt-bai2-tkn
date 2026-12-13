"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def _handle_view(shop):
    """Hiển thị công thức hiện tại và giá khuyến mãi của từng sản phẩm."""
    print(f"Công thức: {shop.formula}")
    for code, name, price, promo in promo_prices(shop):
        print(f"{code} | {name} | {money(price)} -> {money(promo)}")


def _handle_update_formula(shop):
    """Đọc và áp dụng công thức mới; giữ công thức cũ nếu có lỗi hoặc giá âm."""
    text = input("Công thức: ")
    try:
        applied = set_formula(shop, text)
        print(f"Đã áp dụng: {applied}")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_test_formula():
    """Menu phụ chọn giải pháp 1 hoặc 2 để thử công thức với một giá gốc."""
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")
    sub = input("Chọn giải pháp (1-2): ").strip()
    if sub not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Công thức: ")
    price_text = input("Giá gốc: ").strip()
    if not price_text.isdigit():
        print("Lỗi: Giá gốc phải là số nguyên không âm")
        return

    price = int(price_text)
    evaluator = eval_v1 if sub == "1" else eval_v2
    try:
        result = evaluator(text, price)
        print(f"Kết quả: {money(result)}")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_benchmark():
    """Đo thời gian thực thi của hai giải pháp và in bảng so sánh."""
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms_1, ms_2 in rows:
        print(f"{n} | {ms_1:.1f} | {ms_2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            _handle_view(shop)
        elif choice == "2":
            _handle_update_formula(shop)
        elif choice == "3":
            _handle_test_formula()
        elif choice == "4":
            _handle_benchmark()
        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
