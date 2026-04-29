#import mysql.connector

#def get_connection():
    #return mysql.connector.connect(
       # host="db", # host="localhost",
       # user="root",
       # port=3306, # port=8080,
       # password="1234",
       # database="sistema_estudio"
   # )


#Para el docker
import mysql.connector
import time

def get_connection():
    for i in range(30):  # intenta 30 veces
        try:
            db = mysql.connector.connect(
                host="mysql_db",
                user="root",
                password="1234",
                database="sistema_estudio",
                port=3306
            )
            print("✅ Conectado a MySQL")
            return db
        except Exception as e:
            print(f"⏳ Esperando MySQL... intento {i+1}")
            time.sleep(3)

    raise Exception("❌ No se pudo conectar a MySQL")

    