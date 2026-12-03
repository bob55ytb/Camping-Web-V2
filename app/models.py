import os
import pymysql
from werkzeug.security import generate_password_hash, check_password_hash

TABLE = "user"


def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        cursorclass=pymysql.cursors.DictCursor
    )


def get_user_by_email(email):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(f"SELECT * FROM {TABLE} WHERE email = %s", (email,))
            return cursor.fetchone()
    finally:
        conn.close()


def create_user(prenom, nom, email, password):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                f"INSERT INTO {TABLE} (username, password, law, dateajouts, nom, prenom, email) "
                f"VALUES (%s, %s, %s, NOW(), %s, %s, %s)",
                (email, generate_password_hash(password), "client", nom, prenom, email)
            )
        conn.commit()
    finally:
        conn.close()


def verify_password(user, password):
    """Vérifie le mot de passe tapé avec le hash en base"""
    return check_password_hash(user["password"], password)