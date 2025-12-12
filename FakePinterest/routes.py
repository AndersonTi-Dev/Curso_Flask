# Criar as rotas
from flask import render_template, url_for
from FakePinterest import app, login_manager
from flask_login import login_required
from FakePinterest.forms import FormCriarConta, FormLogin

@login_manager.user_loader
def load_user(id_usuario):
    return Usuario.query.get(int(id_usuario))

@app.route('/', methods=["GET", "POST"])
def homepage():
    #formlogin = FormLogin()
    return render_template('homepage.html')
    #return 'teteste '

@app.route('/criarconta')
def criarconta():
    formcriarcont = FormCriarConta()
    return render_template('criarconta.html', form=formcriarcont)

@app.route('/perfil/<usuario>')
@login_required
def perfil(usuario):
    return render_template('perfil.html', usuario=usuario)

