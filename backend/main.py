from fastapi import FastAPI
import psycopg2

app = FastAPI()

def get_conn():
    return psycopg2.connect(
        host="db",
        database="poi",
        user="user",
        password="password"
    )

@app.get("/")
def home():
    return {"mensaje": "API funcionando"}

@app.get("/puntos")
def listar():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT nombre, categoria FROM puntos;")
    data = cur.fetchall()
    return data

@app.get("/cercanos")
def cercanos(lat: float, lon: float, radio: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT nombre FROM puntos
        WHERE ST_DWithin(
            ubicacion,
            ST_MakePoint(%s, %s)::geography,
            %s
        );
    """, (lon, lat, radio))
    return cur.fetchall()

from pydantic import BaseModel

class Punto(BaseModel):
    nombre: str
    descripcion: str
    categoria: str
    lat: float
    lon: float

@app.post("/puntos")
def crear_punto(punto: Punto):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO puntos (nombre, descripcion, categoria, ubicacion)
        VALUES (%s, %s, %s, ST_MakePoint(%s, %s))
    """, (punto.nombre, punto.descripcion, punto.categoria, punto.lon, punto.lat))
    conn.commit()
    return {"mensaje": "Punto agregado"}

@app.get("/categoria")
def por_categoria(cat: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT nombre FROM puntos WHERE categoria=%s;", (cat,))
    return cur.fetchall()
