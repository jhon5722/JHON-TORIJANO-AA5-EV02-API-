
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os

# Inicializar la aplicación Flask con la carpeta de templates
app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))

# Habilitar CORS para permitir solicitudes desde la página web
CORS(app)

# Base de datos simulada para usuarios (en un entorno real, usarías una base de datos)
users = {}

@app.route('/', methods=['GET'])
def index():
    """
    Ruta para servir la página HTML de prueba.
    Retorna la interfaz web para interactuar con los endpoints de autenticación.
    """
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    """
    Ruta para el registro de nuevos usuarios.
    Recibe un nombre de usuario y una contraseña en formato JSON.
    Retorna un mensaje de éxito o error según corresponda.
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # Validar que se proporcionen ambos campos
    if not username or not password:
        return jsonify({'message': 'Se requiere nombre de usuario y contraseña'}), 400

    # Verificar que el usuario no exista previamente
    if username in users:
        return jsonify({'message': 'El usuario ya existe'}), 409

    # Guardar el nuevo usuario en la base de datos simulada
    users[username] = {'password': password} # En un entorno real, la contraseña debería ser hasheada
    return jsonify({'message': 'Registro exitoso'}), 201

@app.route('/login', methods=['POST'])
def login():
    """
    Ruta para el inicio de sesión de usuarios existentes.
    Recibe un nombre de usuario y una contraseña para autenticación.
    Retorna un mensaje de autenticación satisfactoria o error.
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # Validar que se proporcionen ambos campos
    if not username or not password:
        return jsonify({'message': 'Se requiere nombre de usuario y contraseña'}), 400

    # Buscar el usuario en la base de datos simulada
    user = users.get(username)

    # Comparar las credenciales (en un entorno real, compararías el hash de la contraseña)
    if user and user['password'] == password:
        return jsonify({'message': 'Autenticación satisfactoria'}), 200
    else:
        return jsonify({'message': 'Error en la autenticación'}), 401

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
