from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

arq = "dados.json"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/enviar", methods=["POST"])
def enviar():
    nome = request.form.get("nome").strip()
    telefone = request.form.get("telefone").strip()
    email = request.form.get("email").strip()

    if not all((nome, telefone, email)): 
        return "Preencha nome, telefone e email!", 400
    
    try: 
        clientes = carregar_dados()
        
    except json.JSONDecodeError: 
        app.logger.exception("O arquivo de cadastros contém JSON inválido")
        return "Não foi possivel salvar o cadastro", 400
    
    clientes.append({"nome": nome, "telefone": telefone, "email": email})
    salvar_dados(clientes)

    return redirect(url_for("index"))

def salvar_dados(lista): 
    with open(arq, "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, indent=4, ensure_ascii=False)

def carregar_dados(): 
    try:
        with open(arq, "r", encoding="utf-8") as arquivo: 
            return json.load(arquivo)
    except FileNotFoundError: 
        return []
    
if __name__ == '__main__': 
    app.run(debug=True) 

