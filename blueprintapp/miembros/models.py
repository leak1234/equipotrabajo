from blueprintapp.app import db

class Miembro(db.Model):
    __tablename__ = "miembros"
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    
    # RELACIÓN: Permite acceder a las tareas de un miembro con 'miembro.tareas'
    tareas = db.relationship('Tarea', backref='asignado', lazy=True)

    def __repr__(self):
        return f"<MIEMBRO: {self.nombre} - {self.email}>"