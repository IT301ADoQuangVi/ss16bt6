"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def main():
    """Chạy vòng lặp menu; lỗi nhập liệu không làm chương trình dừng."""
    cart = {"SRM0101": 2, "TONER22": 1}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                if cart:
                    print(", ".join(f"{sku} x{quantity}" for sku, quantity in cart.items()))
                else:
                    print("Giỏ hàng trống.")
            elif choice == "2":
                product_text = input("Sản phẩm: ")
                sku, quantity = add_item(cart, product_text)
                print(f"Giỏ có {sku} x{quantity}.")
            elif choice == "3":
                sku_text = input("SKU cần bỏ: ")
                remove_item(cart, sku_text)
                print("Đã bỏ 1 sản phẩm.")
            elif choice == "4":
                pasted = input("Các dòng sản phẩm (ngăn cách bằng dấu chấm phẩy): ")
                count = merge_lines(cart, pasted)
                print(f"Đã gộp {count} dòng. Giỏ có {len(cart)} sản phẩm.")
            elif choice == "5":
                print("n | list (byte) | set (byte) | dict (byte)")
                for row in memory_report(SIZES):
                    print(" | ".join(str(value) for value in row))
            elif choice == "6":
                print("Đã lưu giỏ hàng. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
