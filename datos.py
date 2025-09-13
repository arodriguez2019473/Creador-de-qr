import random
import io
import base64
import qrcode

from flask import Blueprint, jsonify, request, send_file
from db.conexion import obtener_conexion
from datetime import datetime


datos_bp = Blueprint('datos', __name__)

# mensajes de error y exito
msg_error = {"error": "Faltan datos carnal"}
msg_exito = {"mensaje": "Datos recibidos correctamente"} 
# ni utilizo el de exito XD pero bueno por si acaso

def obtener_datos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM usuarios;")
    datos = cursor.fetchall()
    cursor.close()
    conexion.close()
    return datos

@datos_bp.route('/agregar', methods=["POST"])
def agregar_datos():
    data = request.get_json()

    usuario: dict = {
        "nombre": data.get("nombre"),
        "edad": data.get("edad"),
        "id_usuario": data.get("id"),
    }

    if not usuario["nombre"] or not usuario["edad"] or not usuario["id_usuario"]:
        return jsonify(msg_error), 400

    fecha_actual = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    dato_random = random.randint(1, 100)

    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()

        cursor.execute(
            """
            INSERT INTO usuarios (id_usuario, nombre, edad, fecha, dato_random)
            VALUES (%s, %s, %s, %s, %s);
            """,
            (
                usuario["id_usuario"],
                usuario["nombre"],
                usuario["edad"],
                fecha_actual,
                dato_random,
            ),
        )

        conexion.commit()
        cursor.close()
        conexion.close()

        respuesta = {
            "mensaje": "Usuario agregado correctamente",
            "nombre": usuario["nombre"],
            "edad": usuario["edad"],
            "id": usuario["id_usuario"],
            "fecha": fecha_actual,
            "dato_random": dato_random,
        }

        datos_texto = str(respuesta)

        qr = qrcode.make(datos_texto)

        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")
        buffer.seek(0)

        return send_file(buffer, mimetype="image/png", as_attachment=True, download_name="usuario_qr.png")

    except Exception as e:
        return jsonify({"error": str(e)}), 500
