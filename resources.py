from flask import make_response, render_template
from flask_restful import Resource

# Creamos los Recursos (mediante clases y objetos):
# Los recursos van a poder ejecutar dos acciones (métodos) -> Get y Post

class PantallaDeInicio(Resource):
    def get(self):

        contenido = render_template('index.html')

        return make_response(contenido)

class HolaMundo(Resource):
    def get(self):
        return {'Hola': 'Mundo!'}