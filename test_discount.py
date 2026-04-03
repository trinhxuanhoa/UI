import unittest
from unittest.mock import patch
import io

from discount import calculate_discount

class TestDecisionTable(unittest.TestCase):
    def test_decision_table_cases(self):
        print("\n" + "="*50)
        print("BẮT ĐẦU CHẠY KIỂM THỬ BẢNG QUYẾT ĐỊNH (18 TEST CASES)")
        print("="*50)
        
        # M mapping: 1 (COD), 2 (E-wallet), 3 (Credit Card)
        # Cấu trúc: (Mã TC, V, M, Kết quả mong đợi in ra màn hình)
        test_data = [
            ("TC_DT_01", "50000", "1", "Ngoài phạm vi hệ thống"),
            ("TC_DT_02", "300000", "1", "0 VNĐ"),
            ("TC_DT_03", "700000", "1", "0 VNĐ"),
            ("TC_DT_04", "1500000", "1", "75.000 VNĐ"),
            ("TC_DT_05", "5000000", "1", "100.000 VNĐ"),
            ("TC_DT_06", "25000000", "1", "Ngoài phạm vi hệ thống"),
            ("TC_DT_07", "50000", "2", "Ngoài phạm vi hệ thống"),
            ("TC_DT_08", "300000", "2", "0 VNĐ"),
            ("TC_DT_09", "700000", "2", "70.000 VNĐ"),
            ("TC_DT_10", "1500000", "2", "150.000 VNĐ"),
            ("TC_DT_11", "5000000", "2", "200.000 VNĐ"),
            ("TC_DT_12", "25000000", "2", "Ngoài phạm vi hệ thống"),
            ("TC_DT_13", "50000", "3", "Ngoài phạm vi hệ thống"),
            ("TC_DT_14", "300000", "3", "0 VNĐ"),
            ("TC_DT_15", "700000", "3", "0 VNĐ"),
            ("TC_DT_16", "1500000", "3", "0 VNĐ"),
            ("TC_DT_17", "5000000", "3", "750.000 VNĐ"),
            ("TC_DT_18", "25000000", "3", "Ngoài phạm vi hệ thống")
        ]

        for tc_id, v, m, expected in test_data:
            with self.subTest(tc_id=tc_id, v=v, m=m):
                method_name = "COD" if m=='1' else "E-wallet" if m=='2' else "Credit Card"
                print(f"\n[{tc_id}] Input: V={v}, M={m} ({method_name})")
                
                with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
                     patch('builtins.input', side_effect=[v, m]):
                    calculate_discount()
                    output = mock_stdout.getvalue()
                
                actual_result = output.strip().split('\n')[-1]
                print(f"-> Chờ đợi: {expected} | Trả về: {actual_result}")
                
                # Kiểm tra kết quả
                self.assertIn(expected, output, f"Failed tại {tc_id}: Chờ {expected} nhưng được {actual_result}")

class TestBoundaryValue(unittest.TestCase):
    def test_boundary_value_cases(self):
        print("\n" + "="*50)
        print("BẮT ĐẦU CHẠY KIỂM THỬ GIÁ TRỊ BIÊN (16 TEST CASES)")
        print("="*50)
        
        test_data = [
            ("TC_BVA_01", "99999", "1", "Ngoài phạm vi hệ thống"),
            ("TC_BVA_02", "100000", "1", "0 VNĐ"),
            ("TC_BVA_03", "100001", "1", "0 VNĐ"),
            ("TC_BVA_04", "499999", "2", "0 VNĐ"),
            ("TC_BVA_05", "500000", "2", "50.000 VNĐ"),
            ("TC_BVA_06", "500001", "2", "50.000 VNĐ"),
            ("TC_BVA_07", "999999", "1", "0 VNĐ"),
            ("TC_BVA_08", "1000000", "1", "50.000 VNĐ"),
            ("TC_BVA_09", "1000001", "1", "50.000 VNĐ"),
            ("TC_BVA_10", "1999999", "3", "0 VNĐ"),
            ("TC_BVA_11", "2000000", "3", "300.000 VNĐ"),
            ("TC_BVA_12", "2000001", "3", "300.000 VNĐ"),
            ("TC_BVA_13", "1999999", "2", "199.999 VNĐ"),
            ("TC_BVA_14", "2000000", "2", "200.000 VNĐ"),
            ("TC_BVA_15", "19999999", "3", "2.999.999 VNĐ"),
            ("TC_BVA_16", "20000000", "3", "3.000.000 VNĐ")
        ]

        for tc_id, v, m, expected in test_data:
            with self.subTest(tc_id=tc_id, v=v, m=m):
                method_name = "COD" if m=='1' else "E-wallet" if m=='2' else "Credit Card"
                print(f"\n[{tc_id}] Input: V={v}, M={m} ({method_name})")
                
                with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
                     patch('builtins.input', side_effect=[v, m]):
                    calculate_discount()
                    output = mock_stdout.getvalue()
                
                actual_result = output.strip().split('\n')[-1]
                print(f"-> Chờ đợi: {expected} | Trả về: {actual_result}")
                
                self.assertIn(expected, output, f"Failed tại {tc_id}: Chờ {expected} nhưng được {actual_result}")

class TestDiscountC2(unittest.TestCase):

    def test_value_error(self):
        print("\n[Ca Test Ngoại Lệ] Input: V='abc'")
        # Bắt đầu chặn input/output
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
             patch('builtins.input', side_effect=['abc']):
            calculate_discount()
            output = mock_stdout.getvalue()
            
        # Đã thoát khỏi chặn, in kết quả thật ra màn hình
        print(f"-> Chương trình trả về: {output.strip()}")
        self.assertIn("Lỗi: Vui lòng nhập số nguyên hợp lệ!", output)

    def test_invalid_v_range(self):
        print("\n[Ca C2_01] Input: V=50.000, M=1")
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
             patch('builtins.input', side_effect=['50000', '1']):
            calculate_discount()
            output = mock_stdout.getvalue()
            
        print(f"-> Chương trình trả về: {output.strip()}")
        self.assertIn("Ngoài phạm vi hệ thống", output)

    def test_cod_no_discount(self):
        print("\n[Ca C2_02] Input: V=500.000, M=1 (COD)")
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
             patch('builtins.input', side_effect=['500000', '1']):
            calculate_discount()
            output = mock_stdout.getvalue()
            
        # Hàm strip() giúp cắt bớt các dấu xuống dòng thừa cho đẹp
        print(f"-> Chương trình trả về: {output.strip().split(chr(10))[-1]}") 
        self.assertIn("0 VNĐ", output)

    def test_cod_normal_discount(self):
        print("\n[Ca C2_03] Input: V=1.500.000, M=1 (COD)")
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
             patch('builtins.input', side_effect=['1500000', '1']):
            calculate_discount()
            output = mock_stdout.getvalue()
            
        print(f"-> Chương trình trả về: {output.strip().split(chr(10))[-1]}")
        self.assertIn("75.000 VNĐ", output)

    def test_cod_cap_discount(self):
        print("\n[Ca C2_04] Input: V=5.000.000, M=1 (COD - Chạm Cap 100k)")
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
             patch('builtins.input', side_effect=['5000000', '1']):
            calculate_discount()
            output = mock_stdout.getvalue()
            
        print(f"-> Chương trình trả về: {output.strip().split(chr(10))[-1]}")
        self.assertIn("100.000 VNĐ", output)

    def test_invalid_m(self):
        print("\n[Ca C2_10] Input: V=500.000, M=4 (M không hợp lệ)")
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
             patch('builtins.input', side_effect=['500000', '4']):
            calculate_discount()
            output = mock_stdout.getvalue()
            
        print(f"-> Chương trình trả về: {output.strip().split(chr(10))[-1]}")
        self.assertIn("Phương thức thanh toán không hợp lệ!", output)

class TestDiscountAllUses(unittest.TestCase):
    def test_all_uses_cases(self):
        print("\n" + "="*50)
        print("BẮT ĐẦU CHẠY KIỂM THỬ DÒNG DỮ LIỆU - ĐỘ PHỦ ALL-USES (10 TEST CASES)")
        print("="*50)
        
        # Cấu trúc: (Mã TC, V, M, Kết quả mong đợi in ra màn hình)
        # Các test cases này khớp chính xác với bảng test report All-Uses trong file báo cáo LaTeX
        test_data = [
            ("AU_01", "50000", "1", "Ngoài phạm vi hệ thống"),
            ("AU_02", "500000", "1", "0 VNĐ"),
            ("AU_03", "1500000", "1", "75.000 VNĐ"),
            ("AU_04", "5000000", "1", "100.000 VNĐ"),
            ("AU_05", "300000", "2", "0 VNĐ"),
            ("AU_06", "1500000", "2", "150.000 VNĐ"),
            ("AU_07", "5000000", "2", "200.000 VNĐ"),
            ("AU_08", "1500000", "3", "0 VNĐ"),
            ("AU_09", "5000000", "3", "750.000 VNĐ"),
            ("AU_10", "500000", "4", "Phương thức thanh toán không hợp lệ!")
        ]

        for tc_id, v, m, expected in test_data:
            with self.subTest(tc_id=tc_id, v=v, m=m):
                # Xác định tên phương thức để in log cho đẹp
                method_name = "COD" if m=='1' else "E-wallet" if m=='2' else "Credit Card" if m=='3' else "Không hợp lệ"
                print(f"\n[{tc_id}] Input: V={v}, M={m} ({method_name})")
                
                # Mock luồng I/O (Chặn input từ bàn phím và output ra màn hình)
                with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout, \
                     patch('builtins.input', side_effect=[v, m]):
                    calculate_discount()
                    output = mock_stdout.getvalue()
                
                # Trích xuất dòng kết quả cuối cùng
                actual_result = output.strip().split('\n')[-1]
                print(f"-> Chờ đợi: {expected} | Trả về: {actual_result}")
                
                # Kiểm thử tự động (Assertion)
                self.assertIn(expected, output, f"Failed tại {tc_id}: Chờ {expected} nhưng được {actual_result}")
if __name__ == '__main__':
    unittest.main()