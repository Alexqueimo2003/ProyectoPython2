from flask import Flask, render_template, request, redirect, url_for
from src.config import cargar_configuracion
from src import model, controller

cargar_configuracion()
app = Flask(__name__)

@app.route("/")
def index():
  pagina = request.args.get("pagina", default=1, type=int)
  mensaje = request.args.get("mensaje", default="")
  buscar_id = request.args.get("buscar_id", type=int)
  editar_id = request.args.get("editar_id", type=int)

  usuario_buscado = None
  if buscar_id:
    usuario_buscado = model.obtener_usuario_por_id(buscar_id)
    if not usuario_buscado:
      mensaje = f"No se encontró ningún usuario activo con ID {buscar_id}."

  usuario_editar = None
  if editar_id:
    usuario_editar = model.obtener_usuario_por_id(editar_id)

  usuarios, pagina_actual, total_paginas = model.listar_usuarios(pagina=pagina, por_pagina=10)

  return render_template(
    "index.html",
    usuarios=usuarios,
    pagina=pagina_actual,
    total_paginas=total_paginas,
    mensaje=mensaje,
    usuario_buscado=usuario_buscado,
    usuario_editar=usuario_editar,
  )

@app.route("/crear", methods=["POST"])
def crear():
  nombre = request.form.get("nombre", "")
  correo = request.form.get("correo", "").strip()
  password = request.form.get("password", "")

  if not controller.validar_nombre(nombre):
    return redirect(url_for("index", mensaje="Error: el nombre no puede estar vacío."))
  if not controller.validar_correo(correo) or model.correo_existe(correo):
    return redirect(url_for("index", mensaje="Error: correo inválido o ya registrado."))
  if not controller.validar_password(password):
    return redirect(url_for("index", mensaje="Error: la contraseña debe tener al menos 12 caracteres."))

  nuevo_id = model.crear_usuario(nombre.strip(), correo, password)
  return redirect(url_for("index", mensaje=f"Usuario creado correctamente con ID {nuevo_id}."))

@app.route("/actualizar/<int:usuario_id>", methods=["POST"])
def actualizar(usuario_id):
  nombre = request.form.get("nombre", "").strip() or None
  correo = request.form.get("correo", "").strip() or None
  password = request.form.get("password", "") or None

  if correo and (not controller.validar_correo(correo) or model.correo_existe(correo, excluir_id=usuario_id)):
    return redirect(url_for("index", mensaje="Error: correo inválido o ya en uso."))
  if password and not controller.validar_password(password):
    return redirect(url_for("index", mensaje="Error: la contraseña debe tener mínimo 12 caracteres."))

  if model.actualizar_usuario(usuario_id, nombre, correo, password):
    return redirect(url_for("index", mensaje="Usuario actualizado correctamente."))
  return redirect(url_for("index", mensaje="No se pudo actualizar el usuario."))

@app.route("/eliminar/<int:usuario_id>", methods=["POST"])
def eliminar(usuario_id):
  if model.eliminar_usuario(usuario_id):
    return redirect(url_for("index", mensaje="Usuario eliminado lógicamente."))
  return redirect(url_for("index", mensaje="No se encontró el usuario activo."))

if __name__ == "__main__":
  app.run(debug=True)
