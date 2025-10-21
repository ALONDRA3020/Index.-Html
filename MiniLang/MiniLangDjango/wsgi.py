import os
from django.core.wsgi import get_wsgi_application

# Nombre del módulo de configuración principal de tu proyecto Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_proyecto.settings')

application = get_wsgi_application()