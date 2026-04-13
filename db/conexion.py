
# db/conexion.py
import os
import configparser
from mysql.connector import pooling, Error

# Leer archivo config.ini
config = configparser.ConfigParser()
config_path = os.path.join("config", "config.ini")

try:
    config.read(config_path)
    DB_CONFIG = {
        "host": config["mysql"]["host"],
        "user": config["mysql"]["user"],
        "password": config["mysql"]["password"],
        "database": config["mysql"]["database"],
        "port": int(config["mysql"]["port"]),
    }
except Exception as e:
    print(f"CRÍTICO: No se pudo leer config.ini en {config_path}: {e}")
    DB_CONFIG = {}

pool = None

def init_pool(size=5):
    """
    Inicializa el pool de conexiones.
    """
    global pool
    if not DB_CONFIG:
        return
    if pool is None:
        try:
            pool = pooling.MySQLConnectionPool(
                pool_name="mypool",
                pool_size=size,
                **DB_CONFIG
            )
        except Error as e:
            print("Error fatal al crear el pool de conexiones:", e)

def get_connection():
    """
    Obtiene una conexión desde el pool. Retorna None si falla.
    """
    global pool
    try:
        if pool is None:
            init_pool()
        if pool:
            return pool.get_connection()
    except Exception as e:
        print(f"Error al obtener conexión del pool: {e}")
    return None
