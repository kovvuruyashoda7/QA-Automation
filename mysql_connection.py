
import mysql.connector

# Establish database connection
connection = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="MYsql@root123",
    database="ecommerce_db"
)

# Check connection
if connection.is_connected():
    print("MySQL Database Connected Successfully!")

# Close connection
connection.close()

print("Database Connection Closed")
