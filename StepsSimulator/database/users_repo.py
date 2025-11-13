from database.database_conn import get_connection  # Импорт функции для подключения к базе данных


# 🔍 Получение пользователя по логину
def get_user_by_login(login: str):
    # Устанавливаем соединение с базой данных
    with get_connection() as conn:
        cursor = conn.cursor()
        # SQL-запрос для поиска пользователя по логину
        cursor.execute(
            "SELECT id, login, password_hash, first_name, last_name, email FROM users WHERE login = ?",
            (login,)
        )
        row = cursor.fetchone()  # Получаем одну строку результата

        # Если пользователь не найден — возвращаем None
        if row is None:
            return None

        # Если пользователь найден — формируем словарь с данными
        user = {
            "id": row[0],
            "login": row[1],
            "password_hash": row[2],
            "first_name": row[3],
            "last_name": row[4],
            "email": row[5]
        }
        return user



# 🧱 Добавление нового пользователя в базу данных
def insert_user(user_dict: dict):
    # Извлекаем данные из словаря
    login = user_dict["login"]
    password_hash = user_dict["password"]
    first_name = user_dict["first_name"]
    last_name = user_dict["last_name"]
    email = user_dict["email"]
    created_at = user_dict["created_at"]

    # Подключаемся к базе и выполняем INSERT-запрос
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (login, password_hash, first_name, last_name, email, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (login, password_hash, first_name, last_name, email, created_at)
        )
        conn.commit()  # Фиксируем изменения в базе


# insert_user({
#     "login": "nikodfgla123",
#     "password": "SecurePass!2024",
#     "first_name": "Nicodfglas",
#     "last_name": "Petrdgdfgdfgdfov",
#     "email": "nicolas.petrov@exdsfgdfgample.com",
#     "created_at": "2025-02-12 14:30:00"
# })
#
# insert_user
#
# update_user
#
# проверку уникальности логина