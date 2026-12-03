from flask import Flask
from controllers.home_controller import home_bp

app = Flask(__name__)

# Registrando o controller (Blueprint)
app.register_blueprint(home_bp)

if __name__ == '__main__':
    app.run(debug=True, port="5000", host='0.0.0.0')