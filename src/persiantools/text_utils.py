"""
ماژول پردازش متن فارسی
"""

def normalize_text(text: str) -> str:
    """
    نرمال‌سازی متن فارسی
    - تبدیل ی عربی به فارسی
    - تبدیل ک عربی به فارسی
    - حذف فاصله‌های اضافی
    """
    if not text:
        return text
    
    text = text.replace('ي', 'ی')
    text = text.replace('ك', 'ک')
    text = ' '.join(text.split())
    
    return text


def persian_to_english_numbers(text: str) -> str:
    """
    تبدیل اعداد فارسی به انگلیسی
    مثلاً: "۱۲۳" -> "123"
    """
    if not text:
        return text
    
    persian_numbers = {
        '۰': '0', '۱': '1', '۲': '2', '۳': '3', '۴': '4',
        '۵': '5', '۶': '6', '۷': '7', '۸': '8', '۹': '9'
    }
    
    for persian, english in persian_numbers.items():
        text = text.replace(persian, english)
    
    return text
from langdetect import detect

def detect_language(text: str) -> str:
    """
    تشخیص خودکار زبان متن
    بازگشت: 'fa' برای فارسی، 'en' برای انگلیسی، 'ar' برای عربی، 'mixed' برای مختلط
    """
    if not text:
        return "unknown"
    
    # حروف منحصر به فرد فارسی
    persian_unique = set("پچژگ")
    # حروف منحصر به فرد عربی
    arabic_unique = set("ك")
    # حروف انگلیسی
    english_chars = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    
    has_persian = False
    has_arabic = False
    has_english = False
    
    for char in text:
        if char in persian_unique:
            has_persian = True
        elif char in arabic_unique:
            has_arabic = True
        elif char in english_chars:
            has_english = True
    
    # اگر ترکیبی از زبان‌ها داشتیم
    if has_persian and has_english:
        return "mixed_fa_en"
    if has_arabic and has_english:
        return "mixed_ar_en"
    if has_persian and has_arabic:
        return "mixed_ar_fa"
    if has_persian:
        return "fa"
    if has_arabic:
        return "ar"
    if has_english:
        return "en"
    
    # اگر حروف خاص نداشتیم، از langdetect استفاده کن
    try:
        lang = detect(text)
        return lang
    except:
        return "unknown"
def validate_iran_mobile(number: str) -> bool:
    """
    اعتبارسنجی شماره موبایل ایران
    الگوی معتبر: ۰۹۱۲۳۴۵۶۷۸۹ یا 9123456789
    """
    import re
    # حذف فاصله و خط تیره
    number = number.replace(" ", "").replace("-", "").replace("_", "")
    
    # الگوی شماره موبایل: 09XX... یا 9XX...
    pattern = r"^(0|98)?9\d{9}$"
    
    if re.match(pattern, number):
        return True
    return False
