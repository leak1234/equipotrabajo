from flask import render_template, request, redirect, url_for, Blueprint, flash
from flask_login import login_user, logout_user, login_required, current_user
from blueprintapp.app import db, bcrypt  
from blueprintapp.miembros.models import Miembro

bp_core = Blueprint('bp_core', __name__, template_folder='templates')

@bp_core.route("/")
@login_required 
def index():
    return render_template('core/index.html')

@bp_core.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
        
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        usuario = Miembro.query.filter_by(email=email).first()
        
        if usuario and bcrypt.check_password_hash(usuario.password, password):
            login_user(usuario)
            flash('¡Sesión iniciada correctamente!', 'success')
            return redirect(url_for('bp_core.index'))
        else:
            flash('Credenciales incorrectas. Intenta nuevamente.', 'danger')
            
    return render_template('core/login.html')


@bp_core.route("/register", methods=['GET', 'POST'])
def register():
    # Si el usuario ya está autenticado, redirigir al índice para evitar registro innecesario
    if current_user.is_authenticated:
        return redirect(url_for('bp_core.index'))
        
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Validar si el correo ya existe en la base de datos para evitar duplicados
        usuario_existente = Miembro.query.filter_by(email=email).first()
        if usuario_existente:
            flash('Ese correo ya está registrado. Por favor, inicia sesión.', 'warning')
            return redirect(url_for('bp_core.register'))
            
        # Encriptar y guardar el nuevo usuario con Bcrypt para mayor seguridad
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        nuevo_usuario = Miembro(nombre=nombre, email=email, password=hashed_password)
        
        db.session.add(nuevo_usuario)
        db.session.commit()
        
        flash('¡Cuenta creada con éxito! Ahora puedes iniciar sesión.', 'success')
        return redirect(url_for('bp_core.login'))
        
    return render_template('core/register.html')

@bp_core.route("/logout")
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión correctamente.', 'info')
    return redirect(url_for('bp_core.login'))