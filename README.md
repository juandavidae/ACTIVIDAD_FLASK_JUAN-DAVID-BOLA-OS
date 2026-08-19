# 🛍️ Sistema de Tienda Online — Flask & SQLAlchemy

Aplicación web para gestión de catálogo comercial y compras en línea desarrollada bajo el patrón MVC con **Python (Flask)**, **SQLAlchemy ORM** y **Bootstrap 5**. El proyecto implementa los principios de Programación Orientada a Objetos (POO) mediante herencia y polimorfismo en los tipos de producto, control de acceso basado en roles (RBAC), gestión de estado de compras en sesión y persistencia relacional en base de datos.

---

## 📋 Requisitos del Entorno

- **Python 3.10** o superior.
- **Git** instalado.
- Gestor de base de datos relacional (**PostgreSQL** o SQLite).

---

## 🛠️ Guía de Despliegue Local

### 1. Clonar el proyecto
```bash
git clone [https://github.com/juandavidae/ACTIVIDAD_FLASK_JUAN-DAVID-BOLA-OS.git]
cd tienda_online

2. Configurar el entorno virtual
Windows (PowerShell / CMD):

Bash
python -m venv venv
venv\Scripts\activate
Linux / macOS:

Bash
python3 -m venv venv
source venv/bin/activate
3. Instalar librerías requeridas
Bash
pip install -r requiriments.txt
4. Variables de entorno
Crea un archivo .env en el directorio raíz del proyecto con la configuración de conexión:

Fragmento de código
SECRET_KEY=clave_de_seguridad_flask
DATABASE_URL=postgresql://postgres:tu_password@localhost:5432/tienda_db
5. Preparar la base de datos
Ejecuta el script de inicialización para crear las tablas y sembrar los registros base:

Bash
python init_db.py
6. Levantar la aplicación
Bash
python app.py

Administrador	 admin@tienda.com	            admin123
Cliente       	cliente@tienda.com	        cliente123


<img width="1920" height="951" alt="carrito" src="https://github.com/user-attachments/assets/4fd8a757-1b85-44f9-b4ac-8dc23457c45f" />
<img width="1920" height="944" alt="detalle" src="https://github.com/user-attachments/assets/bee40713-d279-430d-af18-709119e89e52" />
<img width="1920" height="950" alt="home" src="https://github.com/user-attachments/assets/71b37058-7eee-42b6-ae5b-f4b631a3783e" />

