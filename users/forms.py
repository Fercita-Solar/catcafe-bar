# users/forms.py
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group, Permission

# Permiso que usaremos para el grupo Staff
MODELO_PERMISO = 'menuitem' # Cambia esto al modelo que desees controlar
NOMBRE_PERMISO_STAFF = f'add_{MODELO_PERMISO}' # Ejemplo: 'add_menuitem'

class BaseRegistrationForm(UserCreationForm):
    # Formulario base para crear el usuario, se reutiliza en ambos

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            self.assign_group_and_permissions(user)
        return user

    def assign_group_and_permissions(self, user):
        # Esta función será implementada en las clases hijas
        raise NotImplementedError("Debe implementarse en la subclase.")

class StaffRegistrationForm(BaseRegistrationForm):
    """
    Crea un usuario y lo asigna al grupo 'Staff', dándole permisos de
    agregar al modelo de elección (ej. Cat).
    """
    def assign_group_and_permissions(self, user):
        group, created = Group.objects.get_or_create(name='Staff')
        
        if created:
            # Si el grupo se crea, le asignamos el permiso de agregar objetos
            try:
                # Obtenemos el permiso para agregar nuestro modelo (ej. add_cat)
                permission = Permission.objects.get(codename=NOMBRE_PERMISO_STAFF)
                group.permissions.add(permission)
            except Permission.DoesNotExist:
                # Este error ocurre si no has corrido las migraciones o no existe el modelo
                print(f"⚠️ Advertencia: No se encontró el permiso '{NOMBRE_PERMISO_STAFF}'.")

        user.groups.add(group)
        user.is_staff = True # Debe poder acceder al panel de Django
        user.save()

class CatLoverRegistrationForm(BaseRegistrationForm):
    """
    Crea un usuario y lo asigna al grupo 'AmanteGato', sin permisos de Staff
    para el admin.
    """
    def assign_group_and_permissions(self, user):
        group, created = Group.objects.get_or_create(name='AmanteGato')
        # El grupo AmanteGato no requiere permisos especiales ni acceso al admin
        user.groups.add(group)
        user.is_staff = False
        user.save()