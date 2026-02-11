from flask import Flask
from flask_restful import Api
from routes import crear_rutas

# Creamos el servidor app
app = Flask(__name__)
# La API es el programa que espera recibir el objeto de Flask (que corre en el servidor)
api = Api(app)

crear_rutas(api)

# Ejecutamos la aplicación con el método .run
app.run(port=8080, debug=True)
# 127.0.0.1 -> LoopBack | IP Local
# port=8080 -> Port
# debug=True es para desarrollo