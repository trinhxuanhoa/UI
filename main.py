def calculate_discount():
    try:
        # Nhập giá trị đơn hàng (V)
        v = int(input("Nhập giá trị đơn hàng (V): "))
        
        # Nhập phương thức thanh toán (M)
        print("Chọn phương thức thanh toán:")
        print("1: COD | 2: E-wallet | 3: Credit Card")
        m = int(input("Nhập lựa chọn (1/2/3): "))
        
        # Kiểm tra điều kiện biên hệ thống (Input không hợp lệ)
        if v < 100000 or v > 20000000:
            print("Lỗi: Input không hợp lệ (Ngoài phạm vi hệ thống)!")
            return
            
        discount = 0
        
        # Xử lý logic tính toán giảm giá theo từng phương thức
        if m == 1:
            # 1: COD
            if v >= 1000000:
                discount = int(v * 0.05)  # Giảm 5%
                if discount > 100000:
                    discount = 100000     # Cap tối đa 100k
                    
        elif m == 2:
            # 2: E-wallet
            if v >= 500000:
                discount = int(v * 0.10)  # Giảm 10%
                if discount > 200000:
                    discount = 200000     # Cap tối đa 200k
                    
        elif m == 3:
            # 3: Credit Card
            if v >= 2000000:
                discount = int(v * 0.15)  # Giảm 15% (Không giới hạn)
                
        else:
            print("Lỗi: Phương thức thanh toán không hợp lệ!")
            return
            
        # In ra kết quả, định dạng phân cách hàng nghìn bằng dấu chấm
        formatted_discount = f"{discount:,}".replace(',', '.')
        print(f"-> Số tiền giảm giá (Expected Output): {formatted_discount} VNĐ")
        
    except ValueError:
        print("Lỗi: Vui lòng nhập số nguyên hợp lệ!")

if __name__ == "__main__":
    calculate_discount()