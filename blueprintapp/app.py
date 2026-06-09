from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__, template_folder='templates')
    
    # Clave secreta para el manejo seguro de sesiones y mensajes flash
    app.config['SECRET_KEY'] = 'clave_secreta_upea_2026'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bd_equipo.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Inicialización de extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    
    # Redirección en caso de intentar acceder a rutas protegidas sin login
    login_manager.login_view = 'bp_core.login'
    login_manager.login_message = "Por favor, inicia sesión para acceder al sistema."
    login_manager.login_message_category = "danger"

    # Cargador de usuario desde la sesión
    from blueprintapp.miembros.models import Miembro
    @login_manager.user_loader
    def load_user(user_id):
        return Miembro.query.get(int(user_id))
    
    # Importación de Blueprints
    from blueprintapp.miembros.routes import bp_miembro
    from blueprintapp.core.routes import bp_core
    from blueprintapp.tareas.routes import bp_tarea
    
    # Registro de Blueprints
    app.register_blueprint(bp_miembro, url_prefix="/miembros")
    app.register_blueprint(bp_core, url_prefix="/")
    app.register_blueprint(bp_tarea, url_prefix="/tareas")
    
    return app