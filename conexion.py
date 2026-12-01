from sqlalchemy import create_engine

USUARIO = "aurum"
PASSWORD = "ac123456"  
HOST = "10.9.120.5"
PUERTO = "3306"
BASE_DATOS = "Aurum-Curve"


def obtener_conexion():
    cadena = (
        f"mysql+pymysql://{USUARIO}:{PASSWORD}@{HOST}:{PUERTO}/{BASE_DATOS}"
    )
    return create_engine(cadena)
