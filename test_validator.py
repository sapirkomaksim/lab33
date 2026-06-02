import pytest
from validator import is_valid_password

# --- Тестування коректності (Завдання 3: перевірка валідних даних) ---

def test_valid_passwords():
    # Паролі, які точно відповідають усім вимогам
    assert is_valid_password("SecurePass2026") == True
    assert is_valid_password("SuperSecret1") == True

def test_boundary_length():
    # Крайній випадок: пароль має рівно 8 символів (Валідація вимоги 1)
    # Цей тест має успішно пройти, але через нашу помилку він впаде!
    assert is_valid_password("Valid123") == True 

# --- Тестування виняткових ситуацій (Завдання 4: перевірка невалідних даних) ---

def test_too_short():
    assert is_valid_password("Short1") == False

def test_no_uppercase():
    assert is_valid_password("nouppercase123") == False

def test_no_digit():
    assert is_valid_password("NoDigitsHere") == False

def test_contains_forbidden_word():
    assert is_valid_password("MyPassword123") == False