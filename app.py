# app.py

from flask import Flask
from routes.calculator_routes import calculator_bp


def create_app():
    app = Flask(__name__)
    app.register_blueprint(calculator_bp) # pluga a rota calculator_4
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)