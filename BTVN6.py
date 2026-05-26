# --- THU THẬP DỮ LIỆU ---
patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))
spo2_level = int(input("Nhập nồng độ oxy trong máu (SpO2 - %): "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))
has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng gõ 'yes' hoặc 'no'): ").lower()

# --- XỬ LÝ LOGIC ---

# 1. Phân luồng y khoa
if spo2_level < 90 or heart_rate > 120:
    triage_result = "Báo động ĐỎ (Cấp cứu khẩn)"
elif 90 <= spo2_level <= 95 or 100 <= heart_rate <= 120:
    triage_result = "Báo động VÀNG (Theo dõi sát)"
else:
    triage_result = "XANH (Khám thường)"

# 2. Tính viện phí
if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance == "yes":
    fee = 250000
else:
    fee = 500000

# --- HIỂN THỊ KẾT QUẢ ---
print("\n" + "="*30)
print("PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print(f"Bệnh nhân: {patient_name}")
print(f"Kết quả phân luồng: {triage_result}")
print(f"Viện phí tạm ứng: {fee:,} VNĐ")
print("="*30)

# --- LOG HỆ THỐNG ---
print("\n[LOG HỆ THỐNG]")
print(f"patient_name: {patient_name} ({type(patient_name)})")
print(f"patient_age: {patient_age} ({type(patient_age)})")
print(f"spo2_level: {spo2_level} ({type(spo2_level)})")
print(f"heart_rate: {heart_rate} ({type(heart_rate)})")
print(f"has_insurance: {has_insurance} ({type(has_insurance)})")