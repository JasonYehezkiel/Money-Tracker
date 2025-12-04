from flask import Flask
from flask_mysqldb import MySQL
from flask_cors import CORS
from app.config import Config

mysql = MySQL()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # inisialisasi MySQL
    mysql.init_app(app)

    # Mengaktifkan CORS untuk integrasi frontend
    CORS(app)

    # Register routes
    with app.app_context():
        from app.routes import bp as routes_bp
        app.register_blueprint(routes_bp)

    return app
