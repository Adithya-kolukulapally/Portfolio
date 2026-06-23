import sys
try:
    import PIL
    print("PIL version:", PIL.__version__)
except ImportError:
    print("PIL not installed")

try:
    import pytesseract
    print("pytesseract installed")
except ImportError:
    print("pytesseract not installed")

try:
    import easyocr
    print("easyocr installed")
except ImportError:
    print("easyocr not installed")
