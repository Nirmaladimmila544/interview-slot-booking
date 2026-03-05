import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="interview_booking"
)

cursor = conn.cursor(dictionary=True)