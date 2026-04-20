from flask import Flask, render_template, request, flash, redirect, url_for
import os

app = Flask(__name__)
app.secret_key = 'cyberpunk_secret_key' # Cambiar en producción

# Datos simulados para el portafolio
SKILLS = [
    {"name": "Python / Flask", "level": 90, "icon": "bi-code-slash"},
    {"name": "JavaScript / React", "level": 85, "icon": "bi-lightning-fill"},
    {"name": "HTML5 / CSS3", "level": 95, "icon": "bi-layout-sidebar-inset"},
    {"name": "PostgreSQL / MongoDB", "level": 80, "icon": "bi-database-fill"},
    {"name": "Docker / Git", "level": 75, "icon": "bi-terminal-fill"}
]

PROJECTS = [
    {
        "title": "Cyber-Ecom",
        "description": "Tienda online con estética futurista y pagos integrados.",
        "image": "https://images.unsplash.com/photo-1614850523296-d8c1af93d400?auto=format&fit=crop&w=800&q=80",
        "tags": ["Flask", "Stripe", "Bootstrap"]
    },
    {
        "title": "Neural Tasker",
        "description": "Gestor de tareas con IA para optimizar el flujo de trabajo.",
        "image": "https://images.unsplash.com/photo-1550745165-9bc0b252726f?auto=format&fit=crop&w=800&q=80",
        "tags": ["Python", "OpenAI", "React"]
    },
    {
        "title": "Gamer Connect",
        "description": "Red social para encontrar compañeros de equipo en tiempo real.",
        "image": "https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&w=800&q=80",
        "tags": ["Socket.io", "Node.js", "Redis"]
    }
]

GAMING_SETUP = {
    "specs": [
        "CPU: AMD Ryzen 9 5900X",
        "GPU: NVIDIA RTX 4080",
        "RAM: 64GB DDR4 3600MHz",
        "Storage: 2TB NVMe Gen4"
    ],
    "gear": [
        "Monitor: LG UltraGear 34' Curved",
        "Keyboard: Keychron Q1 Custom",
        "Mouse: Logitech G Pro X Superlight",
        "Audio: Beyerdynamic DT 990 Pro"
    ]
}

@app.route('/')
def home():
    return render_template('index.html', skills=SKILLS, setup=GAMING_SETUP)

@app.route('/projects')
def projects():
    return render_template('projects.html', projects=PROJECTS)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Aquí se podría procesar el mensaje (enviar email, guardar en DB, etc.)
        flash(f'¡Gracias {name}! Tu mensaje ha sido enviado a la red neuronal.', 'success')
        return redirect(url_for('contact'))
        
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
