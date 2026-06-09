from blueprintapp.app import db

class Tarea(db.Model):
    __tablename__ = "tareas"
    
    id = db.Column(db.Integer, primary_key=True)
    descripcion = db.Column(db.String, nullable=False)
    completado = db.Column(db.Boolean, nullable=False, default=False)
    
    # Llave foránea que conecta la tarea a un miembro específico
    miembro_id = db.Column(db.Integer, db.ForeignKey('miembros.id'), nullable=True)

    def __repr__(self):
        return f"<TAREA: {self.descripcion}> - Completado: {self.completado}>"