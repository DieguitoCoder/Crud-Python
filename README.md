# CRUD en Python + Flask + SQLAlchemy + PostgreSQL

Este proyecto es un CRUD básico de usuarios construido con **Flask**, **SQLAlchemy** y **PostgreSQL**.  
Permite realizar operaciones de:

- Crear usuarios
- Listar usuarios
- Editar usuarios
- Eliminar usuarios

Incluye además:
- Estructura organizada del proyecto
- Templates minimalistas (HTML + CSS simple)
- Conexión a PostgreSQL usando SQLAlchemy ORM

No incluye autenticación ni login (por decisión del proyecto actual).

---

## 📁 Estructura del proyecto

/Crud Python
│── main.py # Punto de entrada de la app Flask
│── database.py # Configuración SQLAlchemy y sesión
│── models.py # Modelo User
│── crud.py # Funciones CRUD con SQLAlchemy
│── .gitignore
│── requirements.txt # Dependencias (si se generó)
│
└── web/
├── templates/
│ ├── index.html
│ ├── create.html
│ └── edit.html
└── static/
└── styles.css (si se usa)


---

## 🛠️ Tecnologías utilizadas

- **Python 3**
- **Flask**
- **SQLAlchemy**
- **PostgreSQL**
- **psycopg2**
- HTML + CSS minimalista

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/tuusuario/tu-repo.git
cd tu-repo
```

2. Crear entorno virtual (opcional)

```
python -m venv venv
venv\Scripts\activate
```
3. Instalar dependencias
```
pip install -r requirements.txt
```
4. Configurar base de datos PostgreSQL
   
CREATE DATABASE crud_usuarios;
Actualizar la cadena en database.py:
DATABASE_URL = "postgresql+psycopg2://postgres:Admin*@localhost:5432/crud_usuarios"

5. Ejecutar la app
```
python main.py
```
Luego abre en el navegador:
http://127.0.0.1:5000/

✅ Funcionalidades
● Página principal

Lista todos los usuarios con opciones de Editar y Eliminar.

● Crear usuario

Formulario para agregar nombre y correo.

● Editar usuario

Formulario que carga datos existentes y permite actualizar.

● Eliminar usuario

Borra el registro con confirmación simple.

🧩 Pendientes o posibles mejoras

Autenticación de usuarios

Diseño más avanzado con Tailwind o Bootstrap

Paginación para listas grandes

API REST con endpoints JSON

Dockerización del proyecto


---
By : DieguitoCoder
