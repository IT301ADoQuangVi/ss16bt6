"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import re
import sys

LINE_PATTERN = re.compile(r"^([A-Z0-9]{4,10})\s+x([0-9]+)$", re.IGNORECASE)


def parse_line(text):
    """Đọc một dòng SKU xSỐ và trả về SKU in hoa cùng số lượng."""
    raw_text = str(text).strip()
    match = LINE_PATTERN.fullmatch(raw_text)
    if match is None:
        raise ValueError("Dòng sản phẩm sai dạng: " + raw_text)
    sku = match.group(1).upper()
    quantity = int(match.group(2))
    if not 1 <= quantity <= 50:
        raise ValueError("Dòng sản phẩm sai dạng: " + raw_text)
    return sku, quantity


def add_item(cart, text):
    """Thêm sản phẩm hoặc cộng số lượng; giữ nguyên thứ tự SKU xuất hiện lần đầu."""
    sku, quantity = parse_line(text)
    new_quantity = cart.get(sku, 0) + quantity
    if new_quantity > 50:
        raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)
    cart[sku] = new_quantity
    return sku, new_quantity


def remove_item(cart, sku_text):
    """Bỏ SKU khỏi giỏ và trả về số lượng đã bỏ."""
    sku = str(sku_text).strip().upper()
    if sku not in cart:
        raise ValueError("Giỏ không có " + sku)
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Kiểm tra và gộp toàn bộ nội dung dán; nếu lỗi thì giỏ ban đầu không đổi."""
    lines = str(pasted).split(";")
    parsed_lines = [parse_line(line) for line in lines]
    updated_cart = cart.copy()
    for sku, quantity in parsed_lines:
        new_quantity = updated_cart.get(sku, 0) + quantity
        if new_quantity > 50:
            raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)
        updated_cart[sku] = new_quantity
    cart.clear()
    cart.update(updated_cart)
    return len(parsed_lines)


def memory_report(sizes):
    """Đo riêng vùng chứa list, set, dict với n SKU khác nhau, không tính chuỗi."""
    rows = []
    for size in sizes:
        skus = [f"HS{i:06d}" for i in range(size)]
        sku_set = set(skus)
        sku_dict = dict.fromkeys(skus, 1)
        rows.append((size, sys.getsizeof(skus), sys.getsizeof(sku_set), sys.getsizeof(sku_dict)))
    return rows
