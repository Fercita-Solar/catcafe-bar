import os 
import django
# No importamos nada de Django todavía.

# --------------------------------------------------------------------------
# 1. CONFIGURACIÓN DE ENTORNO (Debe ir antes de cualquier importación de Django)
# --------------------------------------------------------------------------
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'catcafebar.settings')
django.setup()

# --------------------------------------------------------------------------
# 2. IMPORTE LOS MODELOS NECESARIOS (Ahora es seguro importarlos)
# --------------------------------------------------------------------------
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.db import transaction # También debe ir después del setup

# --------------------------------------------------------------------------
# --- DEFINICIÓN DE PERMISO Y GRUPOS ---
# --------------------------------------------------------------------------

# Aseguramos que el permiso exista. Usamos el modelo MenuItem de tu API.
try:
    from api.models import MenuItem # Importar el modelo aquí
    content_type = ContentType.objects.get_for_model(MenuItem)
    add_menuitem_perm, created_perm = Permission.objects.get_or_create(
        codename='add_menuitem',
        name='Can add ítem de menú api',
        content_type=content_type,
    )
    if created_perm:
        print(f"Permiso '{add_menuitem_perm.codename}' creado.")
except Exception as e:
    # Capturar este error si el modelo no existe o no se han migrado las apps
    print(f"ADVERTENCIA: Falló la obtención del permiso 'add_menuitem'. Error: {e}")
    add_menuitem_perm = None

# 1. Crear o obtener el Grupo Staff
staff_group, created_staff = Group.objects.get_or_create(name='Staff')
if created_staff and add_menuitem_perm:
    staff_group.permissions.add(add_menuitem_perm) 
    print(f"Grupo Staff creado con permiso 'add_menuitem'.")

# 2. Crear o obtener el Grupo AmanteGato
catlover_group, created_catlover = Group.objects.get_or_create(name='AmanteGato')
if created_catlover:
    print("Grupo AmanteGato creado.")

# --------------------------------------------------------------------------
# --- CREACIÓN DE 5 USUARIOS (3 Staff, 2 AmanteGato) ---
# --------------------------------------------------------------------------

user_data = [
    # 3 Usuarios Staff 
    {'username': 'jefe_michi', 'email': 'jefe@michi.cl', 'password': 'michi', 'is_staff': True, 'group': staff_group},
    {'username': 'caja_ronroneo', 'email': 'caja@michi.cl', 'password': 'michi', 'is_staff': True, 'group': staff_group},
    {'username': 'admin_torta', 'email': 'torta@michi.cl', 'password': 'michi', 'is_staff': True, 'group': staff_group},
    
    # 2 Usuarios AmanteGato
    {'username': 'cliente_feliz', 'email': 'cliente1@michi.cl', 'password': 'cliente', 'is_staff': False, 'group': catlover_group},
    {'username': 'catlover_vip', 'email': 'cliente2@michi.cl', 'password': 'cliente', 'is_staff': False, 'group': catlover_group},
]

print("\n--- Creando usuarios de prueba... ---")
created_count = 0

for data in user_data:
    try:
        user, created = User.objects.get_or_create(username=data['username'])
        if created:
            user.email = data['email']
            user.set_password(data['password'])
            user.is_staff = data['is_staff']
            user.groups.add(data['group']) 
            user.save()
            created_count += 1
            print(f"✅ Creado: {data['username']} (Grupo: {data['group'].name})")
        else:
            print(f"⏭️ Usuario ya existe: {data['username']}")
    except Exception as e:
        print(f"❌ Error al crear {data['username']}: {e}")

if created_count > 0:
    print("\n¡Operación completada!")