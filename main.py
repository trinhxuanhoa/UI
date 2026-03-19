def calculate_discount(order_value: int, payment_method: str) -> int:
    """
    Tính toán số tiền giảm giá dựa trên giá trị đơn hàng và phương thức thanh toán.
    
    :param order_value: Giá trị đơn hàng (VNĐ)
    :param payment_method: Phương thức thanh toán ("COD", "E-wallet", "Credit Card")
    :return: Số tiền được giảm (VNĐ)
    """
    
    # 1. Kiểm tra giới hạn giá trị đơn hàng (Out of range)
    if order_value < 100000 or order_value > 20000000:
        raise ValueError(f"Lỗi: Giá trị đơn hàng {order_value} VNĐ nằm ngoài phạm vi cho phép (100k - 20M).")

    discount_amount = 0

    # 2. Xử lý logic cho từng phương thức thanh toán
    if payment_method == "COD":
        if order_value >= 1000000:
            discount_amount = int(order_value * 0.05)
            # Giới hạn số tiền giảm tối đa là 100.000 VNĐ
            discount_amount = min(discount_amount, 100000)
            
    elif payment_method == "E-wallet":
        if order_value >= 500000:
            discount_amount = int(order_value * 0.10)
            # Giới hạn số tiền giảm tối đa là 200.000 VNĐ
            discount_amount = min(discount_amount, 200000)
            
    elif payment_method == "Credit Card":
        if order_value >= 2000000:
            discount_amount = int(order_value * 0.15)
            # Không giới hạn số tiền giảm tối đa
            
    else:
        raise ValueError("Lỗi: Phương thức thanh toán không hợp lệ.")

    return discount_amount


# ==========================================
# CHẠY THỬ NGHIỆM VỚI CÁC TEST CASE GIÁ TRỊ BIÊN
# ==========================================
if __name__ == "__main__":
    test_cases = [
        # (Giá trị V, Phương thức M, Kết quả kỳ vọng, Ghi chú)
        (99999, "COD", "Lỗi", "V < 100K"),
        (100000, "COD", 0, "Biên dưới COD"),
        (100001, "COD", 0, "Trên biên dưới COD"),
        (1000000, "E-wallet", 100000, "Giảm 10% của 1M"),
        (19999999, "E-wallet", 200000, "Chạm max cap 200k"),
        (20000000, "Credit Card", 3000000, "Giảm 15% của 20M"),
        (20000001, "Credit Card", "Lỗi", "V > 20M")
    ]

    print(f"{'Giá trị (V)':<15} | {'Phương thức (M)':<15} | {'Kết quả thực tế':<15} | {'Ghi chú'}")
    print("-" * 70)
    
    for v, m, expected, note in test_cases:
        try:
            actual_discount = calculate_discount(v, m)
            result_str = str(actual_discount)
        except ValueError as e:
            result_str = "Lỗi"
            
        # Kiểm tra xem kết quả thực tế có khớp với kỳ vọng không
        status = "✅ PASS" if result_str == str(expected) else "❌ FAIL"
        
        print(f"{v:<15} | {m:<15} | {result_str:<15} | {status} ({note})")