from flask import Flask, render_template, request, redirect, url_for
import json 

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/enviar", methods=["POST"])
def enviar():
    nome = request.form.get("nome")
    telefone = request.form.get("telefone")
    email = request.form.get("email")

    if nome == "" or telefone == "" or email == "": 
        return "Digite alguma coisa"
    else: 
        return redirect(url_for("index"))
    

app.run(debug=True)