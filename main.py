from database import Base, engine, SessionLocal
from crud import create_user, get_users, update_user, delete_user

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --------- PROBANDO EL CRUD ----------
if __name__ == "__main__":
    db = next(get_db())

    # Crear usuario
    user = create_user(db, "Dieguinho", "dieguito@example.com")
    print("Usuario creado:", user.id, user.name)

    # Listar usuarios
    print(get_users(db))

    # Actualizar
    updated = update_user(db, user.id, "Diego", "nuevo@example.com")
    print("Actualizado:", updated.name)

    # Eliminar
    delete_user(db, user.id)
    print("Usuario eliminado.")
