from pathlib import Path  # Pathlib sirve para manejar rutas de carpetas y archivos de forma moderna y multiplataforma
import os

# BASE_DIR representa la carpeta raíz del proyecto (donde está manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent

#  Clave secreta usada por Django para seguridad interna (tokens, sesiones, etc.)
# En producción siempre debes cambiarla por una clave real y segura.
SECRET_KEY = 'django-insecure-reemplaza_esto_por_una_llave_segura'

# DEBUG = True → muestra errores detallados (solo en desarrollo).
# En producción debe estar en False.
DEBUG = True

# '*' significa que acepta conexiones desde cualquier host/IP (útil para pruebas locales).
ALLOWED_HOSTS = ['*']

#  Aplicaciones que se cargan en tu proyecto
INSTALLED_APPS = [
    'django.contrib.admin',          # Panel de administración
    'django.contrib.auth',           # Sistema de usuarios y autenticación
    'django.contrib.contenttypes',   # Permite trabajar con distintos tipos de datos
    'django.contrib.sessions',       # Manejo de sesiones (cookies, login)
    'django.contrib.messages',       # Mensajes temporales entre vistas (ej: "usuario creado con éxito")
    'django.contrib.staticfiles',    # Manejo de archivos estáticos (css, js, imágenes locales)
    'core',
    'posteo', # Tu aplicación principal (no cambiar nombre porque lo pidieron)
    'contact', # aplicación para el formulario de contacto
    'redes.apps.RedesConfig', # aplicación para redes sociales
    'venta',    # añadida (modelo, admin personalizado)
    'gestion',  # app para manejo 404 y otras vistas
    'crispy_forms',
    'crispy_bootstrap5',
    'rest_framework',                   # Para la API
    'users.apps.UsersConfig',           # Para gestión de usuarios y grupos
    'api.apps.ApiConfig',               # Para la API REST
    'consumption.apps.ConsumptionConfig', # Para consumir la API
]

#  Middleware = funciones que procesan cada petición/respuesta
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',  # Protección contra ataques CSRF en formularios
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Archivo principal de urls
ROOT_URLCONF = 'catcafebar.urls'

#  Configuración de plantillas (HTML)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Aquí indicamos la carpeta global de plantillas → /templates/
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,  # Django también buscará plantillas dentro de cada app (ej: core/templates/)
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',        # Info extra en modo debug
                'django.template.context_processors.request',      # Permite acceder a "request" en los templates
                'django.contrib.auth.context_processors.auth',     # Datos de usuario autenticado disponibles en los templates
                'django.contrib.messages.context_processors.messages',  # Permite mostrar mensajes temporales
                'redes.processors.ctx_dict', # registrar context processor 
                'core.context_processors.site_info', # Procesador extra con datos de la app (ej. nombre sitio)
            ],
        },
    },
]

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"  
CRISPY_TEMPLATE_PACK = "bootstrap5"

# Archivo de configuración WSGI (para servidores de producción)
WSGI_APPLICATION = 'catcafebar.wsgi.application'

#  Configuración de base de datos
# Por defecto usa SQLite (un archivo db.sqlite3 en tu carpeta raíz).
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

#  Validación de contraseñas (para usuarios del admin o futuros logins)
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

#  Configuración de idioma y zona horaria
LANGUAGE_CODE = 'es-es'    # Español
TIME_ZONE = 'America/Santiago'  # Zona horaria Chile
USE_I18N = True            # Traducción de interfaces
USE_TZ = True              # Manejo de tiempo con zona horaria

#  Archivos estáticos (CSS, JS, imágenes locales)
STATIC_URL = '/static/'
#STATICFILES_DIRS = [BASE_DIR / "static"]  # Carpeta donde puedes poner archivos estáticos globales
STATICFILES_DIRS = [BASE_DIR / "static"]
#  Archivos subidos por usuarios (ej: fotos, adjuntos)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')  # Asegúrate de que esta carpeta exista

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'sandbox.smtp.mailtrap.io'
EMAIL_PORT = 2525
EMAIL_USE_TLS = True

# Looking to send emails in production? Check out our Email API/SMTP product!
EMAIL_HOST_USER = '4b6748c97842ab'
EMAIL_HOST_PASSWORD = 'cf67216057cace'
# La dirección que quieres que aparezca como remitente.
# Debe estar en formato "Nombre del Remitente <correo@dominio.cl>"
DEFAULT_FROM_EMAIL = 'Cat Café Michimar <admin@catcafebar.cl>'

