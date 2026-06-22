"""
ماژول پردازش متن فارسی
"""

def normalize_text(text: str) -> str:
    """نرمال‌سازی متن فارسی"""
    if not text:
        return text
    text = text.replace('ي', 'ی')
    text = text.replace('ك', 'ک')
    text = ' '.join(text.split())
    return text

def persian_to_english_numbers(text: str) -> str:
    """تبدیل اعداد فارسی به انگلیسی"""
    if not text:
        return text
    persian_numbers = {
        '۰': '0', '۱': '1', '۲': '2', '۳': '3', '۴': '4',
        '۵': '5', '۶': '6', '۷': '7', '۸': '8', '۹': '9'
    }
    for persian, english in persian_numbers.items():
        text = text.replace(persian, english)
    return text

def validate_iran_mobile(number: str) -> bool:
    """اعتبارسنجی شماره موبایل ایران"""
    import re
    number = number.replace(" ", "").replace("-", "").replace("_", "")
    pattern = r"^(0|98)?9\d{9}$"
    return bool(re.match(pattern, number))
