from flask import Flask, jsonify, request

app = Flask(__name__)

# dados fictícios para nossa API
dados = [
    {"id": 1, "nome": "Micael", "idade": "19"},
    {"id": 2, "nome": "Victor", "idade": "17"}
]

# rota inicial
@app.route("/")
def home():
    return "🚀 API de Alunos funcionando!"

# GET
@app.route("/dados", methods=["GET"])
def listar_dados():
    return jsonify(dados)

# POST
@app.route("/dados", methods=["POST"])
def adicionar_dados():
    novo_dados = request.get_json()
    dados.append(dados.novos)
    return jsonify({
        "Notificação": "Nome adicionado com sucesso!",
        "aluno": dados.novos
    })

# PUT
@app.route("/dados/<int:id>", methods=["PUT"])
def atualizar_dados(id):
    for aluno in dados:
        if aluno["id"] == id:
            dados = request.get_json()
            aluno.update(dados)
            return jsonify({
                "Notificação": "Dados atualizados!",
                "aluno": aluno
            })
    return jsonify({"Erro": "Dados não encontrados!"}), 404

# DELETE
@app.route("/dados/<int:id>", methods=["DELETE"])
def deletar_dados(id):
    for aluno in dados:
        if aluno["id"] == id:
           dados.remove(aluno)
        return jsonify({"Mensagem": "Aluno removido com sucesso!"})
    return jsonify({"Erro": "Dados não encontrados!"}), 404

# Roda o app
if __name__ == "__main__":
    app.run(debug=True)

