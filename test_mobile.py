from src.persiantools import validate_iran_mobile

# تست‌ها
numbers = [
    "09123456789",   # ✅
    "9123456789",    # ✅
    "00989123456789", # ✅
    "0912-345-6789", # ✅ (با خط تیره)
    "0912 345 6789", # ✅ (با فاصله)
    "0912345678",    # ❌ (یک رقم کم)
    "091234567890",  # ❌ (یک رقم زیاد)
    "02122334455",   # ❌ (شماره ثابت)
    "0912345678a",   # ❌ (حرف دارد)
]

for num in numbers:
    result = validate_iran_mobile(num)
    status = "✅" if result else "❌"
    print(f"{status} {num} -> {result}")