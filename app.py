from flask import Flask
from datos import datos_bp

import json


app = Flask(__name__)

app.register_blueprint(datos_bp ,url_prefix='/datos')


if __name__ == '__main__':
    app.run(debug=True)