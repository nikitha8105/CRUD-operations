import psycopg2

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="student_db",
        user="postgres",
        password="Nikitha",
        port="5432"
    )

    return conn