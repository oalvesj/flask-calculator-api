# routes/calculator_routes.py

from flask import Blueprint, request, jsonify
from services.calculator import calculate_average

# Blueprint = um grupo de rotas que depois "plugamos" no app
calculator_bp = Blueprint("calculator", __name__)

@calculator_bp.route("/calculator_4", methods=["POST"])
def calculator_4():
    # Lê o JSON enviado. silent=True evita que o Flask quebre se vier lixo
    data = request.get_json(silent=True)

    # 1º tratamento de erro: precisa vir um JSON com a chave "numbers"
    if data is None or "numbers" not in data:
        return jsonify({"error": "Envie um JSON com a chave 'numbers'."}), 400

    # Chama a lógica. Se a lista for inválida, ela lança ValueError,
    # que a gente captura aqui e transforma numa resposta de erro bonita.
    try:
        average = calculate_average(data["numbers"])
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    # Deu tudo certo: devolve a média com status 200
    return jsonify({"average": average}), 200