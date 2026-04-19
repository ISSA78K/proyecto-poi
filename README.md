# Sistema de Registro de Puntos de Interés (POI)

## 📌 Descripción
Aplicación web contenerizada que permite registrar y consultar puntos de interés geográficos utilizando una base de datos geoespacial.

---

## 🧱 Arquitectura

El sistema está compuesto por:

- Nginx (proxy inverso)
- FastAPI (backend)
- PostgreSQL + PostGIS (base de datos)

Flujo:
Cliente → Nginx → Backend → Base de Datos

---

## 🐳 Tecnologías utilizadas

- Docker
- Docker Compose
- PostgreSQL + PostGIS
- FastAPI
- Nginx

---

## ⚙️ Requisitos

- Tener Docker instalado

---

## 🚀 Ejecución del proyecto

Clonar o descargar el proyecto y ejecutar:

```bash
docker compose up --build
