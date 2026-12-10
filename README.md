# Gestor de Usuarios (MVC + MySQL + Terminal y Web)

Aplicación desarrollada en Python para gestionar usuarios (crear, listar con paginación, consultar por ID, actualizar y eliminar) utilizando **MySQL**, arquitectura **Modelo-Vista-Controlador (MVC)** y **borrado lógico (*soft delete*)**. Incluye interfaz por **terminal** y una interfaz **web** construida con Flask.

## Funcionalidades

* **Crear usuario:** Valida que el nombre no esté vacío, que el correo tenga formato válido y sea único, y que la contraseña tenga al menos 12 caracteres (capturada de forma oculta y almacenada con hash `bcrypt` + sal individual).
* **Listar usuarios con paginación:** Muestra hasta 10 usuarios activos por página ordenados por `id`, permitiendo navegar entre página anterior y siguiente directamente desde MySQL (`LIMIT` y `OFFSET`).
* **Consultar usuario por ID:** Muestra `id`, `nombre` y `correo` únicamente si el usuario se encuentra activo.
* **Actualizar usuario:** Permite modificar nombre, correo o contraseña de un usuario activo, conservando los campos no editados y actualizando `updated_at`.
* **Eliminar usuario (Soft Delete):** Marca la fecha y hora de eliminación en `deleted_at` y `updated_at` sin borrar la fila de MySQL, reservando el correo electrónico y evitando sobrescribir la fecha original si se intenta eliminar nuevamente.
* **Interfaz Web (Flask):** Permite realizar todas las operaciones CRUD y navegar por el listado paginado desde el navegador reutilizando la lógica del Modelo y las validaciones del Controlador.

## Requisitos previos

* **Python 3.10** o superior (Windows, por uso de `msvcrt` para captura oculta con asteriscos en consola).
* **Servidor MySQL** (XAMPP, MariaDB, WAMP, Laragon o MySQL Server).

## Instalación y ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd ProyectoPython2
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Iniciar la aplicación:**
   * **Modo Terminal:**
     ```bash
     python main.py
     ```
   * **Modo Interfaz Web (Flask):**
     ```bash
     python interfazweb.py
     ```
     Luego abre en tu navegador: `http://127.0.0.1:5000`

## Configuración de Base de Datos y `.env`

1. **Crear la base de datos y la tabla:**
   Abre tu cliente MySQL (phpMyAdmin o MySQL Workbench) y ejecuta el script ubicado en `sql/esquema.sql` para crear la base de datos `gestor_usuarios` y la tabla `usuarios`.

2. **Configurar las variables de entorno:**
   Crea un archivo llamado `.env` en la raíz del proyecto tomando como plantilla `.env.example`:
   ```env
   SERVIDOR=XXXXXXX
   PUERTO=000000
   BASE_DATOS=YYYYYYY
   USUARIO=tu_usuario_mysql
   PASSWORD=tu_contraseña_mysql
   ```
   *(Reemplaza `tu_usuario_mysql` y `tu_contraseña_mysql` con los datos de tu servidor local).*

## Arquitectura, Borrado Lógico y Documentación

* **Arquitectura MVC (`src/` y `templates/`):**
  * **Modelo (`src/model.py`):** Gestiona la conexión a MySQL, consultas parametrizadas, cifrado con `bcrypt` y lógica SQL.
  * **Vistas (`src/view.py` y `templates/index.html`):** Presentan menús y tablas paginadas tanto en consola como en navegador web.
  * **Controlador (`src/controller.py`):** Valida los datos ingresados y coordina el flujo entre Vista y Modelo.
* **Borrado lógico (*Soft Delete*):** En lugar de ejecutar `DELETE`, las bajas actualizan `deleted_at = NOW()`. Todas las consultas de lectura filtran con `WHERE deleted_at IS NULL`, mientras que la restricción `UNIQUE` en `correo` impide reutilizar correos de cuentas eliminadas.
* **Convención de documentación:** Se aplicó la **PEP 257** utilizando el **Estilo Google (*Google Docstring Style*)** para documentar módulos, funciones, parámetros, valores devueltos y excepciones, junto con comentarios explicativos bajo la guía **PEP 8**.

