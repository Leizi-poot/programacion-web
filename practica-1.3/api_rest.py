from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de datos simulada
estudiantes = [
    {'id': 1, 'nombre': 'Ana García', 'carrera': 'ISC', 'semestre': 7},
    {'id': 2, 'nombre': 'Luis Pérez', 'carrera': 'ITIC', 'semestre': 5},
    {'id': 3, 'nombre': 'María López', 'carrera': 'ISC', 'semestre': 9},
]

# GET todos
@app.route('/api/estudiantes', methods=['GET'])
def get_estudiantes():
    return jsonify({'total': len(estudiantes), 'datos': estudiantes})

# GET uno por ID
@app.route('/api/estudiantes/<int:id>', methods=['GET'])
def get_estudiante(id):
    est = next((e for e in estudiantes if e['id'] == id), None)
    if est:
        return jsonify(est)
    return jsonify({'error': 'No encontrado'}), 404

# POST agregar nuevo
@app.route('/api/estudiantes', methods=['POST'])
def add_estudiante():
    nuevo = request.get_json()
    nuevo['id'] = len(estudiantes) + 1
    estudiantes.append(nuevo)
    return jsonify(nuevo), 201

# Ejecutar servidor
if __name__ == '__main__':
    app.run(debug=True)