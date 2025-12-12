from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# --- CONFIGURACIÓN DE LA BASE DE DATOS ---

# Esto creará un archivo llamado 'passwords.db' en tu carpeta
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///passwords.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MODELO DE LA TABLA (TU BASE DE DATOS) ---
class Card(db.Model):
    # El ID es el número único de cada tarjeta
    id = db.Column(db.Integer, primary_key=True)
    
    # TITLE: Aquí guardamos el nombre del servicio (ej: Netflix, Facebook)
    title = db.Column(db.String(100), nullable=False)
    
    # SUBTITLE: Aquí guardamos la CONTRASEÑA generada
    subtitle = db.Column(db.String(100), nullable=False)

# --- RUTAS DE LA PÁGINA WEB ---

# 1. Página de Inicio (Donde se ven todas las tarjetas)
@app.route('/')
def index():
    # Trae todas las tarjetas de la base de datos
    cards = Card.query.all()
    return render_template('index.html', cards=cards)

# 2. Página de Detalle (Al hacer clic en una tarjeta)
@app.route('/card/<int:id>')
def card(id):
    # Busca la tarjeta específica por su ID
    card = Card.query.get_or_404(id)
    return render_template('card.html', card=card)

# 3. Página del Formulario (Donde está el generador)
@app.route('/create')
def create():
    return render_template('create_card.html')

# 4. Función que recibe los datos del formulario y guarda
@app.route('/form_create', methods=['GET', 'POST'])
def form_create():
    if request.method == 'POST':
        # Obtenemos los datos que mandó el HTML
        title = request.form['title']
        subtitle = request.form['subtitle'] # Esta es la contraseña que generó JS

        # Creamos el objeto para guardar
        card = Card(title=title, subtitle=subtitle)

        # Lo guardamos en la base de datos
        try:
            db.session.add(card)
            db.session.commit()
            return redirect('/')
        except:
            return "Hubo un error al guardar la contraseña, bro."
    else:
        return redirect('/')

# --- ARRANQUE DEL PROGRAMA ---
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    
    app.run(debug=True)