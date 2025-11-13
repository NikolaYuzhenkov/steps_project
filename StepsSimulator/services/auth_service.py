import datetime
from typing import Dict, Any
import bcrypt
from database.users_repo import \
    insert_user
from database.users_repo import \
    get_user_by_login  #функция для сравнения логина и пароля потом, что б можно было добавить
from utilities.utils import \
    email_validator
from utilities.utils import \
    password_validation
from utilities.utils import \
    simple_string_validation

def hash_password(password_plain: str):
    # converting password to array of bytes
    password_bytes = password_plain.encode('utf-8')

    # generating the salt
    salt = bcrypt.gensalt()

    # Hashing the password
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)

    # Return Decode hash to store in DB
    return hashed_bytes.decode("utf-8")


def verify_password(password_to_verify: str, hashed_password: str):
    return bcrypt.checkpw(password_to_verify.encode('utf-8'), hashed_password.encode('utf-8'))


def authenticate_user(username: str, password: str):  # проверяет username + password
    user_dict: dict[str, Any] | None = get_user_by_login(username)
    if user_dict is None:
        return None

    if verify_password(password, user_dict.get("password_hash")):
        return user_dict

    else:
        return None


def register_user(login: str, password: str, name: str, last_name: str, email: str):
    # Проверяем:
    # 1. Что пользователь с таким логином ещё не существует
    # 2. Что логин, имя, фамилия корректны (без пробелов и допустимой длины)
    # 3. Что пароль достаточно сложный
    # 4. Что email корректный
    if (
        get_user_by_login(login) is None
        and simple_string_validation(login)
        and simple_string_validation(name)
        and simple_string_validation(last_name)
        and password_validation(password)
        and email_validator(email)
    ):
        # Устанавливаем дату создания
        created_at = datetime.datetime.now()

        # Хешируем пароль перед записью в БД
        hashed_password = hash_password(password)

        # Формируем словарь пользователя для вставки
        user_dict = {
            "login": login,
            "password": hashed_password,
            "first_name": name,
            "last_name": last_name,
            "email": email,
            "created_at": created_at
        }

        # Добавляем пользователя в базу
        insert_user(user_dict)

        # Возвращаем успех
        return True
    else:
        # Возвращаем None, если валидация не прошла или пользователь уже есть
        return None