import random
import string

# Definir todos los símbolos posibles para una contraseña
letras_minusculas = string.ascii_lowercase  # a-z
letras_mayusculas = string.ascii_uppercase  # A-Z
numeros = string.digits  # 0-9
simbolos_especiales = "!@#$%^&*()_+-=[]{}|;:,.<>?~"

# Combinar todos los caracteres
todos_simbolos = letras_minusculas + letras_mayusculas + numeros + simbolos_especiales

print("=" * 50)
print("    ГЕНЕРАТОР ПАРОЛЕЙ")
print("=" * 50)
print("Доступные символы для пароля:")
print("Строчные буквы: {letras_minusculas}")
print("Заглавные буквы: {letras_mayusculas}")
print("Цифры: {numeros}")
print("Специальные символы: {simbolos_especiales}")
print("Общее количество доступных символов: {len(todos_simbolos)}")

while True:
    try:
        longitud = int(input("Введите желаемую длину пароля (минимум 4): "))
        if longitud < 4:
            print("Пароль должен быть минимум 4 символа!")
            continue
        break
    except ValueError:
        print("Введите корректное число!")

# Генерировать пароль
# Убедиться, что в пароле есть хотя бы один символ каждого типа
password = [
    random.choice(letras_minusculas),
    random.choice(letras_mayusculas),
    random.choice(numeros),
    random.choice(simbolos_especiales)
]

# Заполнить остальную часть пароля случайными символами
for _ in range(longitud - 4):
    password.append(random.choice(todos_simbolos))

# Перемешать пароль
random.shuffle(password)
password_final = ''.join(password)

print("" + "=" * 50)
print("Ваш сгенерированный пароль: {password_final}")
print("=" * 50)
print("Свойства пароля:")
print("Длина: {len(password_final)} символов")
print("Содержит строчные буквы: Да")
print("Содержит заглавные буквы: Да")
print("Содержит цифры: Да")
print("Содержит специальные символы: Да")
