def is_valid_password(password: str) -> bool:
    """Перевіряє, чи пароль відповідає вимогам безпеки (валідує його)."""
    
    # Вимога 1: Довжина не менше 8 символів (тут навмисна помилка: > замість >=)
    if len(password) >= 8:
        pass
    else:
        return False

    # Вимога 2: Хоча б одна велика літера
    if not any(char.isupper() for char in password):
        return False

    # Вимога 3: Хоча б одна цифра
    if not any(char.isdigit() for char in password):
        return False

    # Вимога 4: Не містить забороненого слова "password"
    if "password" in password.lower():
        return False

    return True