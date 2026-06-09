from flask import request, render_template, redirect, url_for, Blueprint, flash
from flask_login import login_required
from blueprintapp.app import db
from blueprintapp.tareas.models import Tarea
from blueprintapp.miembros.models import Miembro

bp_tarea = Blueprint('bp_tarea', __name__, template_folder='templates')

@bp_tarea.route("/")
@login_required
def index():
    tareas = Tarea.query.all()
    return render_template('tareas/index.html', tareas=tareas)

@bp_tarea.route("/create", methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'GET':
        miembros = Miembro.query.all()
        return render_template('tareas/create.html', miembros=miembros)
    elif request.method == 'POST':
        descripcion = request.form.get('descripcion')
        completado = True if 'completado' in request.form.keys() else False
        miembro_id = request.form.get('miembro_id')
        if miembro_id == "": miembro_id = None
        
        tarea = Tarea(descripcion=descripcion, completado=completado, miembro_id=miembro_id)
        db.session.add(tarea)
        db.session.commit()
        flash('Tarea asignada con éxito.', 'success')
        return redirect(url_for('bp_tarea.index'))

@bp_tarea.route("/editar/<int:id>", methods=['GET', 'POST'])
@login_required
def edit(id):
    tarea = Tarea.query.get_or_404(id)
    if request.method == 'GET':
        miembros = Miembro.query.all()
        return render_template('tareas/editar.html', tarea=tarea, miembros=miembros)
    elif request.method == 'POST':
        tarea.descripcion = request.form.get('descripcion')
        tarea.completado = True if 'completado' in request.form.keys() else False
        
        miembro_id = request.form.get('miembro_id')
        tarea.miembro_id = None if miembro_id == "" else miembro_id
        
        db.session.commit()
        flash('Cambios en la tarea guardados.', 'success')
        return redirect(url_for('bp_tarea.index'))

@bp_tarea.route("/eliminar/<int:id>")
@login_required
def delete(id):
    tarea = Tarea.query.get_or_404(id)
    db.session.delete(tarea)
    db.session.commit()
    flash('Tarea eliminada.', 'warning')
    return redirect(url_for('bp_tarea.index'))