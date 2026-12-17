from flask import Flask, render_template, request

from dados import oficinas
from processamento import filtrar_oficinas, validar_grupo

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def consultar():
    if request.method == "GET":
        return render_template("oficinas.html")
    if request.method == "POST":
        texto = request.form.get("pessoas", "")
        tamanho, erro = validar_grupo(texto)
        if erro == None:
            resultado = filtrar_oficinas(oficinas, tamanho)
        else:
            resultado = None   
        return render_template("oficinas.html", resultado=resultado, erro=erro)


if __name__ == "__main__":
    app.run()
