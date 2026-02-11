from resources import HolaMundo, PantallaDeInicio

# Creamos la función crear_rutas para mostrarlas y le damos el parámetro api
def crear_rutas(api):
    # ------------------------------------------- #
    # --- AGREGAMOS LOS RECURSOS Y LAS RUTAS: --- #
    # Para acceder a los Recursos lo hacemos por medios de Rutas, parámetros:
    # 1. El Recurso que se va a invocar o ejecutar: HolaMundo
    # 2. La dirección del recurso: '/hola'
    api.add_resource(HolaMundo, '/hola')

    # Ruta de inicio
    api.add_resource(PantallaDeInicio, '/')

