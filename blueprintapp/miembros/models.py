from blueprintapp.app import db
from flask_login import UserMixin

class Miembro(UserMixin, db.Model):
    __tablename__ = "miembros"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False, unique=True)
    password = db.Column(db.String, nullable=False) # Almacenaremos la contraseña encriptada usando Bcrypt para mayor seguridad
    
    # Relación uno a muchos con tareas
    tareas = db.relationship('Tarea', backref='asignado', lazy=True)

    def __repr__(self):
        return f"<MIEMBRO: {self.nombre}> - Email: {self.email}>"