import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import pooling

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("HOST"),
    "user": os.getenv("USER"),
    "password": os.getenv("PASSWORD"),
    "database":os.getenv("DATABASE"),
    "port": os.getenv("PORT", 3306)
}

pool = pooling.MySQLConnectionPool(
    pool_name="mypool",
    pool_size=5,
    **DB_CONFIG
)

def get_conn():

    return pool.get_connection()

def insert_user(data):
   
    conn = get_conn()
    cursor = conn.cursor()
    query = '''
        INSERT INTO user 
        (first_name, last_name, city, country, postal_code, gender, date_of_birth, phone, address, email, state)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    '''
    cursor.execute(query, data)
    conn.commit()
    cursor.close()
    conn.close()

def fetch_all_users():
  
    conn = get_conn()
    cursor = conn.cursor(dictionary=True) 
    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()
    cursor.close()
    conn.close()
    return users
