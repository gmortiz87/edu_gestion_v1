from django.core.management.base import BaseCommand
from core.models import (
    PlanDesarrollo, Vigencia, EntidadAliada, 
    LineaEstrategica, Proyecto, Actividad, ActividadEvidencia
)
from core.services import GoogleDriveService

class Command(BaseCommand):
    help = 'Elimina físicamente todos los registros de prueba y sus carpetas en Google Drive.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Iniciando limpieza de base de datos y Google Drive...'))
        
        try:
            drive_service = GoogleDriveService()
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'No se pudo conectar a Google Drive: {e}'))
            drive_service = None

        # 1. Limpiar Google Drive
        if drive_service:
            self.stdout.write('Eliminando carpetas en Drive...')
            # Recolectar todos los IDs únicos para no repetir peticiones
            ids_to_delete = set()
            for model in [Actividad, Proyecto, LineaEstrategica, Vigencia]:
                ids = model.objects.filter(google_folder_id__isnull=False).values_list('google_folder_id', flat=True)
                ids_to_delete.update(ids)
            
            for folder_id in ids_to_delete:
                if folder_id:
                    drive_service.delete_file(folder_id)

        # 2. Borrado físico en BD (Hard Delete)
        # El orden es importante por las ForeignKeys
        ActividadEvidencia.objects.all().delete()
        Actividad.objects.all().delete()
        Proyecto.objects.all().delete()
        LineaEstrategica.objects.all().delete()
        Vigencia.objects.all().delete()
        EntidadAliada.objects.all().delete()
        PlanDesarrollo.objects.all().delete()

        self.stdout.write(self.style.SUCCESS('Limpieza completada exitosamente (BD y Drive).'))
