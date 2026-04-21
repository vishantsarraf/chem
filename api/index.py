import os
import sys
from flask import Flask, render_template, send_file, redirect

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

template_dir = os.path.join(BASE_DIR, 'templates')
static_dir = os.path.join(BASE_DIR, 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.secret_key = os.environ.get('SECRET_KEY', 'chemistry_lab_secret_key_123')

EXPERIMENTS = [
    {"id": 3, "name": "DETERMINATION OF THE AMOUNT OF SODIUM CARBONATE AND SODIUM HYDROXIDE IN A MIXTURE BY TITRATION", "slug": "exp3"},
]

from calculations.calculation3 import exp3_bp

app.register_blueprint(exp3_bp, url_prefix="/exp3")

@app.route('/')
def index():
    return render_template('index.html', experiments=EXPERIMENTS)

@app.route('/view_pdf')
def view_pdf():
    return redirect("https://drive.google.com/file/d/1oAKSQEotat3-estig18W2_i9f3Xj78yv/view?usp=sharing", code=302)

@app.route('/calculations')
def calculations():
    return render_template('experiments.html', experiments=EXPERIMENTS)

def handler(request, response):
    return app(request.environ, response.start_response)
