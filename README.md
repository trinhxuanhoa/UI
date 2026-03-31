# Dự án Kiểm thử Hệ thống Tính toán Giảm giá Đơn hàng

> Dự án này tập trung vào việc phân tích, thiết kế kịch bản kiểm thử và triển khai logic tính toán số tiền giảm giá cho một hệ thống thương mại điện tử dựa trên giá trị đơn hàng và phương thức thanh toán. Áp dụng cả hai phương pháp: Kiểm thử Hộp đen (Black-box) và Kiểm thử Hộp trắng (White-box).

---

## 1. Mô tả bài toán

Hệ thống tính toán số tiền giảm giá dựa trên hai tham số đầu vào chính:
* **Giá trị đơn hàng (V):** Phạm vi hợp lệ từ **100.000 VNĐ** đến **20.000.000 VNĐ**.
* **Phương thức thanh toán (M):** Bao gồm `COD`, `E-wallet`, và `Credit Card`.

### Quy tắc tính giảm giá:

**1. Nếu M = COD:**
* Giảm **5%** nếu `V >= 1.000.000 VNĐ`.
* Số tiền giảm tối đa (Cap): **100.000 VNĐ**.
* Không giảm (0%) nếu `V < 1.000.000 VNĐ`.

**2. Nếu M = E-wallet:**
* Giảm **10%** nếu `V >= 500.000 VNĐ`.
* Số tiền giảm tối đa (Cap): **200.000 VNĐ**.
* Không giảm (0%) nếu `V < 500.000 VNĐ`.

**3. Nếu M = Credit Card:**
* Giảm **15%** nếu `V >= 2.000.000 VNĐ`.
* Không giới hạn số tiền giảm tối đa.
* Không giảm (0%) nếu `V < 2.000.000 VNĐ`.

---

## 2. Bảng Quyết định (Decision Table)

Dưới đây là bảng phân tích các tổ hợp điều kiện và hành động tương ứng để phục vụ cho việc thiết kế Test Case Hộp đen:

| **Điều kiện** | **R1** | **R2** | **R3** | **R4** | **R5** | **R6** | **R7** | **R8** | **R9** | **R10** | **R11** | **R12** | **R13** | **R14** | **R15** | **R16** | **R17** | **R18** |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| COD | T | T | T | T | T | T | F | F | F | F | F | F | F | F | F | F | F | F |
| E-wallet | - | - | - | - | - | - | T | T | T | T | T | T | F | F | F | F | F | F |
| Credit Card | - | - | - | - | - | - | - | - | - | - | - | - | T | T | T | T | T | T |
| V < 100K | T | F | F | F | F | F | T | F | F | F | F | F | T | F | F | F | F | F |
| 100K <= V < 500K | - | T | F | F | F | F | - | T | F | F | F | F | - | T | F | F | F | F |
| 500K <= V < 1000K | - | - | T | F | F | F | - | - | T | F | F | F | - | - | T | F | F | F |
| 1000K <= V < 2000K | - | - | - | T | F | F | - | - | - | T | F | F | - | - | - | T | F | F |
| 2000K <= V <= 20000K | - | - | - | - | T | F | - | - | - | - | T | F | - | - | - | - | T | F |
| V > 20000K | - | - | - | - | - | T | - | - | - | - | - | T | - | - | - | - | - | T |
| | | | | | | | | | | | | | | | | | | |
| **Hành động** | | | | | | | | | | | | | | | | | | |
| Không giảm giá | | x | x | | | | | x | | | | | | x | x | x | | |
| Giảm 5% (max 100k) | | | | x | x | | | | | | | | | | | | | |
| Giảm 10% (max 200k)| | | | | | | | | x | x | x | | | | | | | |
| Giảm 15% | | | | | | | | | | | | | | | | | x | |
| Lỗi | x | | | | | x | x | | | | | x | x | | | | | x |

---

## 3. Danh sách Ca Kiểm thử Hộp Đen (Black-box Test Cases)

Dựa trên các kỹ thuật thiết kế kịch bản kiểm thử, dưới đây là các ca kiểm thử chi tiết được sinh ra để đảm bảo độ bao phủ các yêu cầu của hệ thống.

### 3.1. Ca Kiểm thử dựa trên Bảng Quyết định (Decision Table Testing)
Bộ test case này sinh ra 18 trường hợp tương ứng với 18 cột (Rule) từ `R1` đến `R18` trong bảng quyết định ở phần 2. Việc này đảm bảo mọi luồng logic kết hợp giữa Giá trị đơn hàng và Phương thức thanh toán đều được kiểm tra.

| Mã TC | Tham chiếu | Phương thức (M) | Giá trị Đơn hàng (V) | Kết quả mong đợi (Giảm giá) | Ghi chú / Hành động |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **TC_DT_01** | `R1` | COD | `50.000` | **Lỗi (Out of range)** | Hệ thống từ chối đơn hàng < 100k |
| **TC_DT_02** | `R2` | COD | `300.000` | `0 VNĐ` | Không đủ điều kiện giảm giá |
| **TC_DT_03** | `R3` | COD | `700.000` | `0 VNĐ` | Không đủ điều kiện giảm giá |
| **TC_DT_04** | `R4` | COD | `1.500.000` | `75.000 VNĐ` | Giảm 5% (Chưa chạm Cap) |
| **TC_DT_05** | `R5` | COD | `5.000.000` | `100.000 VNĐ` | Giảm 5% (Bị giới hạn bởi Cap max 100k) |
| **TC_DT_06** | `R6` | COD | `25.000.000` | **Lỗi (Out of range)** | Hệ thống từ chối đơn hàng > 20M |
| **TC_DT_07** | `R7` | E-wallet | `50.000` | **Lỗi (Out of range)** | Hệ thống từ chối đơn hàng < 100k |
| **TC_DT_08** | `R8` | E-wallet | `300.000` | `0 VNĐ` | Không đủ điều kiện giảm giá |
| **TC_DT_09** | `R9` | E-wallet | `700.000` | `70.000 VNĐ` | Giảm 10% (Chưa chạm Cap) |
| **TC_DT_10** | `R10` | E-wallet | `1.500.000` | `150.000 VNĐ` | Giảm 10% (Chưa chạm Cap) |
| **TC_DT_11** | `R11` | E-wallet | `5.000.000` | `200.000 VNĐ` | Giảm 10% (Bị giới hạn bởi Cap max 200k) |
| **TC_DT_12** | `R12` | E-wallet | `25.000.000` | **Lỗi (Out of range)** | Hệ thống từ chối đơn hàng > 20M |
| **TC_DT_13** | `R13` | Credit Card | `50.000` | **Lỗi (Out of range)** | Hệ thống từ chối đơn hàng < 100k |
| **TC_DT_14** | `R14` | Credit Card | `300.000` | `0 VNĐ` | Không đủ điều kiện giảm giá |
| **TC_DT_15** | `R15` | Credit Card | `700.000` | `0 VNĐ` | Không đủ điều kiện giảm giá |
| **TC_DT_16** | `R16` | Credit Card | `1.500.000` | `0 VNĐ` | Không đủ điều kiện giảm giá |
| **TC_DT_17** | `R17` | Credit Card | `5.000.000` | `750.000 VNĐ` | Giảm 15% (Không có giới hạn Cap) |
| **TC_DT_18** | `R18` | Credit Card | `25.000.000` | **Lỗi (Out of range)** | Hệ thống từ chối đơn hàng > 20M |

### 3.2. Ca Kiểm thử Giá trị Biên (Boundary Value Analysis)
Các mốc giá trị biên quan trọng của hệ thống bao gồm: `100.000` (Min hệ thống), `500.000` (Ngưỡng E-wallet), `1.000.000` (Ngưỡng COD), `2.000.000` (Ngưỡng Credit Card & Điểm chạm Cap của COD/E-wallet), và `20.000.000` (Max hệ thống). Ta tiến hành kiểm thử tại giá trị biên, ngay dưới biên và ngay trên biên.

| Mã TC | Phương thức (M) | Giá trị Đơn hàng (V) | Kết quả mong đợi | Ghi chú Giá trị biên |
| :---: | :--- | :--- | :--- | :--- |
| **TC_BVA_01** | COD | `99.999` | **Lỗi** | Dưới biên tối thiểu hệ thống |
| **TC_BVA_02** | COD | `100.000` | `0 VNĐ` | Tại biên tối thiểu hệ thống |
| **TC_BVA_03** | COD | `100.001` | `0 VNĐ` | Ngay trên biên tối thiểu hệ thống |
| **TC_BVA_04** | E-wallet | `499.999` | `0 VNĐ` | Dưới ngưỡng áp dụng E-wallet |
| **TC_BVA_05** | E-wallet | `500.000` | `50.000 VNĐ` | Tại ngưỡng áp dụng E-wallet |
| **TC_BVA_06** | E-wallet | `500.001` | `50.000 VNĐ` | Ngay trên ngưỡng E-wallet (10% của 500k) |
| **TC_BVA_07** | COD | `999.999` | `0 VNĐ` | Dưới ngưỡng áp dụng COD |
| **TC_BVA_08** | COD | `1.000.000` | `50.000 VNĐ` | Tại ngưỡng áp dụng COD |
| **TC_BVA_09** | COD | `1.000.001` | `50.000 VNĐ` | Ngay trên ngưỡng COD (5% của 1M) |
| **TC_BVA_10** | Credit Card | `1.999.999` | `0 VNĐ` | Dưới ngưỡng áp dụng Credit Card |
| **TC_BVA_11** | Credit Card | `2.000.000` | `300.000 VNĐ` | Tại ngưỡng áp dụng Credit Card |
| **TC_BVA_12** | Credit Card | `2.000.001` | `300.000 VNĐ` | Ngay trên ngưỡng Credit Card (15% của 2M) |
| **TC_BVA_13** | E-wallet | `1.999.999` | `199.999 VNĐ` | Ngay dưới điểm chạm Cap (200k) của E-wallet |
| **TC_BVA_14** | E-wallet | `2.000.000` | `200.000 VNĐ` | Vừa chạm ngưỡng Cap của E-wallet |
| **TC_BVA_15** | Credit Card | `19.999.999` | `2.999.999 VNĐ` | Ngay dưới biên tối đa hệ thống |
| **TC_BVA_16** | Credit Card | `20.000.000` | `3.000.000 VNĐ` | Tại biên tối đa hệ thống |

---

## 4. Kiểm thử Hộp Trắng - Dòng điều khiển (Độ phủ C2)

Để đảm bảo chất lượng mã nguồn (Source code), kỹ thuật kiểm thử dòng điều khiển với **Độ phủ quyết định/nhánh (Branch Coverage - C2)** được áp dụng. Mục tiêu là thiết kế các ca kiểm thử đi qua toàn bộ các nhánh Đúng (True) và Sai (False) của tất cả các câu lệnh điều kiện `if/elif/else` trong hàm tính toán.

Dựa trên Đồ thị dòng điều khiển (CFG) của chương trình, tập hợp 10 ca kiểm thử sau đây được thiết kế để đảm bảo duyệt qua 100% các nhánh logic:

| Mã TC | V (VNĐ) | M | Mục đích kiểm thử (Nhánh bao phủ) | Kết quả kỳ vọng |
| :---: | :--- | :--- | :--- | :--- |
| **C2_01** | `50.000` | `1` | Nhánh True: Lỗi phạm vi V | Lỗi: Ngoài phạm vi hệ thống |
| **C2_02** | `500.000` | `1` | Nhánh `m=1` (True), Nhánh `V >= 1M` (False) | `0 VNĐ` |
| **C2_03** | `1.500.000` | `1` | Nhánh `m=1` (True), Nhánh `V >= 1M` (True), Chưa chạm Cap COD | `75.000 VNĐ` |
| **C2_04** | `5.000.000` | `1` | Nhánh `m=1` (True), Nhánh chạm Cap COD (True) | `100.000 VNĐ` |
| **C2_05** | `300.000` | `2` | Nhánh `m=1` (False), Nhánh `m=2` (True), Nhánh `V >= 500k` (False) | `0 VNĐ` |
| **C2_06** | `1.500.000` | `2` | Nhánh `m=2` (True), Nhánh `V >= 500k` (True), Chưa chạm Cap E-wallet| `150.000 VNĐ` |
| **C2_07** | `5.000.000` | `2` | Nhánh `m=2` (True), Nhánh chạm Cap E-wallet (True) | `200.000 VNĐ` |
| **C2_08** | `1.500.000` | `3` | Nhánh `m=1,2` (False), Nhánh `m=3` (True), Nhánh `V >= 2M` (False) | `0 VNĐ` |
| **C2_09** | `5.000.000` | `3` | Nhánh `m=3` (True), Nhánh `V >= 2M` (True) | `750.000 VNĐ` |
| **C2_10** | `500.000` | `4` | Nhánh else: Các nhánh `m=1, 2, 3` đều False | Lỗi: Phương thức thanh toán... |

---

## 5. Liên kết dự án

Mọi thông tin chi tiết về mã nguồn, bộ test case tự động (`unittest`) hoàn chỉnh và cách triển khai có thể tham khảo tại:
* **Repository:** [https://github.com/trinhxuanhoa/Software_Testing.git](https://github.com/trinhxuanhoa/Software_Testing.git)
* *(Bổ sung link tài liệu chi tiết tại đây nếu có)*