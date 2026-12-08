import mysql.connector

connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="MYsql@root123",
    database="ecommerce_db"
)



cursor = connection.cursor()

query1="INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)"




cursor.execute("select * from products")
records = cursor.fetchall()
for item in records:
    print(item)





