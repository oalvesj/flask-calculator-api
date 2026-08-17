# services/calculator.py

def calculate_average(numbers):
    """Calcula a média aritmética de uma lista de números.

    Lança ValueError se a entrada não for uma lista válida de números.
    """

    # A entrada precisa ser uma lista e não pode estar vazia
    if not isinstance(numbers, list) or len(numbers) == 0:
        raise ValueError("É necessário enviar uma lista não vazia de números.")

    # Todos os itens precisam ser números (int ou float).
    # O check de bool é porque, em Python, True/False contam como int —
    # e a gente não quer aceitar isso como número.
    for item in numbers:
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            raise ValueError("Todos os itens da lista devem ser números.")

    # A média: soma tudo e divide pela quantidade
    return sum(numbers) / len(numbers)
