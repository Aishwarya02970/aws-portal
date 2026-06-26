import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="awsjobportal"
)

print("Database Connected Successfully!")

connection.close()