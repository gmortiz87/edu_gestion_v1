from django.contrib import admin
from .models import (
    PlanDesarrollo, Vigencia, EntidadAliada, 
    LineaEstrategica, Proyecto, Actividad, ActividadEvidencia
)

@admin.register(PlanDesarrollo)
class PlanDesarrolloAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'anio_inicio', 'anio_fin', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre',)

@admin.register(Vigencia)
class VigenciaAdmin(admin.ModelAdmin):
    list_display = ('anio', 'estado', 'activo')
    list_filter = ('estado', 'activo')
    readonly_fields = ('google_folder_id',)

@admin.register(EntidadAliada)
class EntidadAliadaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'activo')
    search_fields = ('nombre',)

@admin.register(LineaEstrategica)
class LineaEstrategicaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'tipo', 'plan_desarrollo', 'activo')
    list_filter = ('tipo', 'plan_desarrollo', 'activo')
    search_fields = ('codigo', 'nombre')
    readonly_fields = ('google_folder_id',)

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'linea', 'vigencia', 'bpin', 'activo')
    list_filter = ('linea', 'vigencia', 'activo')
    search_fields = ('nombre', 'bpin')
    readonly_fields = ('google_folder_id',)

@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'proyecto', 'total_ejecutado', 'activo')
    list_filter = ('proyecto', 'activo')
    search_fields = ('nombre',)
    readonly_fields = ('google_folder_id',)

@admin.register(ActividadEvidencia)
class ActividadEvidenciaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'actividad', 'tipo', 'activo')
    list_filter = ('tipo', 'activo')
    search_fields = ('nombre',)
    readonly_fields = ('google_file_id',)
