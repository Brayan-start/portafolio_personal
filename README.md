# Gamer Portfolio - Flask & Jinja2

Este es un portafolio personal con temática gamer/cyberpunk construido con Python, Flask y Bootstrap 5.

## Requisitos
- Python 3.8+
- pip

## Instalación Local

1.  **Clonar el repositorio o descargar el código.**
2.  **Crear un entorno virtual (recomendado):**
    ```bash
    python -m venv venv
    ```
3.  **Activar el entorno virtual:**
    - En Windows: `venv\Scripts\activate`
    - En Linux/Mac: `source venv/bin/activate`
4.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Ejecutar la aplicación:**
    ```bash
    python app.py
    ```
6.  **Abrir en el navegador:** `http://127.0.0.1:5000`

---

## Cómo subir a GitHub

1.  **Inicializar Git:**
    ```bash
    git init
    ```
2.  **Crear `.gitignore`** para evitar subir archivos innecesarios:
    ```bash
    echo "venv/" > .gitignore
    echo "__pycache__/" >> .gitignore
    echo ".env" >> .gitignore
    ```
3.  **Agregar archivos y hacer commit:**
    ```bash
    git add .
    git commit -m "Initial commit: Gamer Portfolio"
    ```
4.  **Crear un repo en GitHub y vincularlo:**
    ```bash
    git remote add origin https://github.com/TU_USUARIO/TU_REPO.git
    git branch -M main
    git push -u origin main
    ```

---

## Despliegue en Render (Gratis)

Render es una excelente opción para desplegar Flask rápidamente.

1.  **Conecta tu cuenta de GitHub a Render.**
2.  **Crea un nuevo "Web Service".**
3.  **Selecciona tu repositorio del portafolio.**
4.  **Configura los ajustes:**
    - **Runtime:** `Python`
    - **Build Command:** `pip install -r requirements.txt`
    - **Start Command:** `gunicorn app:app`
5.  **Haz clic en "Create Web Service".**
6.  ¡Listo! Render te dará una URL (ej. `mi-portafolio.onrender.com`) para tu sitio en vivo.

---

## Estructura del Proyecto
- `app.py`: Backend y lógica de rutas.
- `static/css/style.css`: Estilos personalizados (Neon, Glow, Cyberpunk).
- `templates/`: Plantillas Jinja2 (Base, Inicio, Proyectos, Contacto).
- `requirements.txt`: Lista de librerías necesarias.
