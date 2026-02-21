from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Proyecto, Actividad, Vigencia, LineaEstrategica
from .services import GoogleDriveService

def get_or_create_folder(instance, name, parent_id):
    """Auxiliar para obtener o crear carpeta y actualizar el modelo."""
    print(f"DEBUG: get_or_create_folder llamado para {name} con parent_id: {parent_id}")
    if not instance.google_folder_id:
        print(f"DEBUG: Intentando crear carpeta '{name}' con padre '{parent_id}'")
        try:
            drive_service = GoogleDriveService()
            folder_id = drive_service.create_folder(name, parent_id)
            if folder_id:
                instance.__class__.objects.filter(pk=instance.pk).update(google_folder_id=folder_id)
                instance.google_folder_id = folder_id
                return folder_id
        except Exception as e:
            print(f"Signal Error (Create Folder): {e}")
    return instance.google_folder_id

@receiver(post_save, sender=Vigencia)
def create_vigencia_folder(sender, instance, created, **kwargs):
    print(f"DEBUG: Procesando signal para {instance} (Vigencia) - Creado: {created}")
    if created and not instance.google_folder_id:
        root_id = getattr(settings, 'GOOGLE_DRIVE_ROOT_FOLDER_ID', 'root')
        get_or_create_folder(instance, f"VIGENCIA {instance.anio}", root_id)

@receiver(post_save, sender=LineaEstrategica)
def create_linea_folder(sender, instance, created, **kwargs):
    print(f"DEBUG: Procesando signal para {instance} (LineaEstrategica) - Creado: {created}")
    if created and not instance.google_folder_id:
        # Manejador de huérfanos: Asegurar que el padre tiene carpeta
        parent = instance.vigencia
        if parent:
            parent_id = parent.google_folder_id
            if not parent_id:
                # Si el padre no tiene carpeta, la creamos ahora
                print(f"DEBUG: Padre (Vigencia) no tiene carpeta. Creándola...")
                root_id = getattr(settings, 'GOOGLE_DRIVE_ROOT_FOLDER_ID', 'root')
                parent_id = get_or_create_folder(parent, f"VIGENCIA {parent.anio}", root_id)
            
            # Nombre de la línea seguido del Plan y la Vigencia como etiquetas al final
            plan_nombre = instance.plan_desarrollo.nombre[:30]
            vigencia_anio = instance.vigencia.anio if instance.vigencia else "S-V"
            # folder_name = f"{instance.codigo} - {instance.nombre} [{plan_nombre}] [{vigencia_anio}]"
            folder_name = f"{instance.codigo} - {instance.nombre} - {vigencia_anio} - {plan_nombre}"
            get_or_create_folder(instance, folder_name, parent_id)

@receiver(post_save, sender=Proyecto)
def create_proyecto_folder(sender, instance, created, **kwargs):
    print(f"DEBUG: Procesando signal para {instance} (Proyecto) - Creado: {created}")
    if created and not instance.google_folder_id:
        parent = instance.linea
        parent_id = parent.google_folder_id
        if not parent_id:
            print(f"DEBUG: Padre (Linea) no tiene carpeta. Creándola...")
            # Recursividad simple para el padre
            create_linea_folder(LineaEstrategica, parent, created=True)
            parent.refresh_from_db()
            parent_id = parent.google_folder_id
            
        folder_name = f"{instance.bpin or 'S-BPIN'} - {instance.nombre[:50]}"
        get_or_create_folder(instance, folder_name, parent_id or 'root')

@receiver(post_save, sender=Actividad)
def create_actividad_folder(sender, instance, created, **kwargs):
    print(f"DEBUG: Procesando signal para {instance} (Actividad) - Creado: {created}")
    if created and not instance.google_folder_id:
        parent = instance.proyecto
        parent_id = parent.google_folder_id
        if not parent_id:
            print(f"DEBUG: Padre (Proyecto) no tiene carpeta. Creándola...")
            create_proyecto_folder(Proyecto, parent, created=True)
            parent.refresh_from_db()
            parent_id = parent.google_folder_id
            
        get_or_create_folder(instance, instance.nombre, parent_id or 'root')
