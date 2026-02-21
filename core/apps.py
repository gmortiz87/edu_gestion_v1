from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        print("DEBUG: Cargando CoreConfig.ready()...")
        import core.signals
        print("DEBUG: CoreConfig.signals importado.")
