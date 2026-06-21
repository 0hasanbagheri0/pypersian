from src.persiantools import persian_to_english_numbers
print(persian_to_english_numbers("۱۲۳۴۵"))  # باید چاپ کنه: 12345
# تست ۵: تبدیل اعداد فارسی به انگلیسی
from src.persiantools import persian_to_english_numbers
result5 = persian_to_english_numbers("۱۲۳۴۵")
print(f"تست ۵: {result5}")  # باید چاپ کنه: 12345

# تست ۶: ترکیب متن و عدد
result6 = persian_to_english_numbers("قیمت: ۱۲۳۴۵ تومان")
print(f"تست ۶: {result6}")  # باید چاپ کنه: قیمت: 12345 تومان

# تست ۷: عدد بدون تغییر
result7 = persian_to_english_numbers("12345")
print(f"تست ۷: {result7}")  # باید چاپ کنه: 12345
