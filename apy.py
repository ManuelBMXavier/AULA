from flask import Flask,render_template
import random

app = Flask(__name__)

visitas=0

@app.route('/')
def index():
    global visitas
    visitas = visitas +1
    curiosidades = ["gosto de futebol","gosto de piza"]

    return render_template("index.html",
                           curiosidade=random.choice(curiosidades),visitas = visitas)
app.run(debug=True, host='0.0.0.0', port=8084)

