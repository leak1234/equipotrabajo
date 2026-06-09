from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_required
from blueprintapp.app import db, bcrypt
from blueprintapp.miembros.models import Miembro

bp_miembro = Blueprint('bp_miembro', __name__, template_folder='templates')

@bp_miembro.route("/")
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template('miembro/index.html', miembros=miembros)

@bp_miembro.route("/create", methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'GET':
        return render_template('miembro/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Encriptar la contraseña usando Bcrypt antes de guardarla en la base de datos para mayor seguridad
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        
        miembro = Miembro(nombre=nombre, email=email, password=hashed_password)
        db.session.add(miembro)
        db.session.commit()
        flash('Nuevo miembro registrado y cuenta activada.', 'success')
        return redirect(url_for('bp_miembro.index'))

@bp_miembro.route("/editar/<int:id>", methods=['GET', 'POST'])
@login_required
def edit(id):
    miembro = Miembro.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('miembro/editar.html', miembro=miembro)
    elif request.method == 'POST':
        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')
        db.session.commit()
        flash('Datos del miembro actualizados con éxito.', 'success')
        return redirect(url_for('bp_miembro.index'))

@bp_miembro.route("/eliminar/<int:id>")
@login_required
def delete(id):
    miembro = Miembro.query.get_or_404(id)
    db.session.delete(miembro)
    db.session.commit()
    flash('Miembro eliminado del sistema.', 'warning')
    return redirect(url_for('bp_miembro.index'))