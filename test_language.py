import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from src.persiantools import detect_language

# تست‌ها
test_cases = [
    ("این یک متن فارسی است", "fa"),
    ("This is an English text", "en"),
    ("هذا نص عربي", "ar"),
    ("این متن فارسی و This is English دارد", "mixed_fa_en"),
    ("سلام و علیکم", "mixed_ar_fa"),
    ("", "unknown")
]

for i, (text, expected) in enumerate(test_cases, 1):
    result = detect_language(text)
    status = "✅" if result == expected else "❌"
    print(f"تست {i}: {status} خروجی: {result} (انتظار: {expected})")
