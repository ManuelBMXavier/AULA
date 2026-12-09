import sqlite3
from flask import Flask,render_template, redirect, request, session
from gpiozero import LED
import random

led = LED(19)
leds = LED(2)

app = Flask(__name__)

connection = sqlite3.connect("db.sqlite")

visitas=0

@app.route('/')
def index():
    global visitas
    visitas = visitas +1
    curiosidades = ["gosto de futebol","gosto de piza"]

    return render_template("index.html",
                           led_status=led.is_lit,
                           curiosidade=random.choice(curiosidades)
                           ,visitas = visitas)

@app.route ('/led/<string:status>')
def led_page(status):

    global led

    if status == "on":
        led.on()
        return redirect ("/")
    elif status == "off":
        led.off()
        return redirect ("/")
    else:
        return "ERROR", 404

@app.route('/leds/<string:status>')
def leds_page(stautus):
    global leds

    if status == "on":
        leds.on()
        return redirect ("/")
    elif status == "off":
        leds.off()
        return redirect ("/")
    else:
        return "ERROR", 404


    
@app.route ("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        login = request.form["name"]
        password = request.form["password"]

        connection = sqlite3.connect("db.sqlite")
        cursor = connection.cursor()

        command = "SELECT * FROM users WHERE name=? AND password=?"
        data = (login, password)

        cursor.execute(command, data)
        user = cursor.fetchone()

        connection.close()

        if user:
            session["login"] = login
            return redirect("/")
        return "Usuário ou senha inválidos"
      er
    return render_template("login.html")

@app.route("/admin")
def admin():
    if not session.get("logged_in"):
        return redirect("/login")
    return render_template("admin.html")


app.run(debug=True, host='0.0.0.0', port=8084, use_reload=False)
