from flask import Flask, render_template, request, redirect, url_for
import json 
import os  

# app = Flask(__name__)

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/enviar", methods=["POST"])
# def enviar():
#     nome = request.form.get("nome")
#     telefone = request.form.get("telefone")
#     email = request.form.get("email")

#     if nome == "" or telefone == "" or email == "": 
#         return "Digite alguma coisa"
#     else: 
#         return redirect(url_for("index"))
      
arq = "dados.json"

def salvar_dados(lista): 
    with open(arq, "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, indent=4, ensure_ascii=False)

def carregar_dados(): 
    if not os.path.exists(arq): 
        return []
    try: 
        with open(arq, "r", encoding="utf-8") as arquivo: 
            return json.load(arquivo)
    except json.JSONDecodeError: 
        return []

salvar_dados([{"nome": "Samuel"}])
print(carregar_dados())
# app.run(debug=True) 