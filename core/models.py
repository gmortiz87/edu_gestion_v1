from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, MinLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

# --- MIXINS & BASE MODELS ---

class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(activo=True)

class BaseModel(models.Model):
    """Base model for Soft Delete and basic Audit."""
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    # Managers
    objects = models.Manager() # Default manager
    active_objects = SoftDeleteManager() # Custom manager for active only

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        """Soft delete instead of physical delete."""
        self.activo = False
        self.save()

# --- ENTIDADES MAESTRAS (ÉPICA 1) ---

class PlanDesarrollo(BaseModel):
    nombre = models.CharField(max_length=255, unique=True)
    anio_inicio = models.IntegerField()
    anio_fin = models.IntegerField()

    def clean(self):
        if self.anio_fin <= self.anio_inicio:
            raise ValidationError("El Año de Fin debe ser estrictamente mayor que el Año de Inicio.")

    def __str__(self):
        return f"{self.nombre} ({self.anio_inicio}-{self.anio_fin})"

class Vigencia(BaseModel):
    anio = models.IntegerField(unique=True)
    estado = models.CharField(
        max_length=10, 
        choices=[('ACTIVA', 'Activa'), ('CERRADA', 'Cerrada')],
        default='ACTIVA'
    )
    google_folder_id = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"Vigencia {self.anio}"

class EntidadAliada(BaseModel):
    """Catálogo de entidades aliadas para proyectos estratégicos."""
    nombre = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.nombre

class LineaEstrategica(BaseModel):
    TIPO_CHOICES = [('ESTRATEGIA', 'Estrategia'), ('INVERSION', 'Inversión')]
    plan_desarrollo = models.ForeignKey(PlanDesarrollo, on_delete=models.PROTECT, related_name='lineas')
    vigencia = models.ForeignKey(Vigencia, on_delete=models.PROTECT, related_name='lineas_estrategicas', null=True) # null=True temporalmente para la migración
    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=255)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    google_folder_id = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

# --- PROYECTOS (ÉPICA 3) ---

class Proyecto(BaseModel):
    FUENTE_CHOICES = [('POAI', 'POAI'), ('REGALIAS', 'Regalías')]
    
    linea = models.ForeignKey(LineaEstrategica, on_delete=models.PROTECT, related_name='proyectos')
    vigencia = models.ForeignKey(Vigencia, on_delete=models.PROTECT, related_name='proyectos')
    nombre = models.TextField()
    
    # Campos dinámicos según tipo de línea
    entidad_aliada = models.ForeignKey(EntidadAliada, on_delete=models.PROTECT, null=True, blank=True)
    
    # Campos financieros (Inversión)
    bpin = models.CharField(max_length=13, null=True, blank=True, validators=[MinLengthValidator(13)])
    codigo_pi = models.CharField(max_length=6, null=True, blank=True, validators=[MinLengthValidator(6)])
    fuente_recursos = models.CharField(max_length=20, choices=FUENTE_CHOICES, null=True, blank=True)
    
    apropiacion_definitiva = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    adicion = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    
    google_folder_id = models.CharField(max_length=255, null=True, blank=True)

    @property
    def presupuesto_total(self):
        return self.apropiacion_definitiva + self.adicion

    def clean(self):
        # Validación por tipo de línea estratégica
        if self.linea.tipo == 'ESTRATEGIA':
            if not self.entidad_aliada:
                raise ValidationError({'entidad_aliada': "La Entidad Aliada es obligatoria para proyectos de tipo ESTRATEGIA."})
        
        elif self.linea.tipo == 'INVERSION':
            if not self.bpin or len(self.bpin) != 13:
                raise ValidationError({'bpin': "El Código BPIN es obligatorio y debe tener 13 caracteres para proyectos de INVERSIÓN."})
            if not self.codigo_pi or len(self.codigo_pi) != 6:
                raise ValidationError({'codigo_pi': "El Código PI es obligatorio y debe tener 6 caracteres para proyectos de INVERSIÓN."})
            if not self.fuente_recursos:
                raise ValidationError({'fuente_recursos': "La Fuente de Recursos es obligatoria para proyectos de INVERSIÓN."})

    def __str__(self):
        return self.nombre

# --- ACTIVIDADES Y EVIDENCIAS (ÉPICA 4) ---

class Actividad(BaseModel):
    proyecto = models.ForeignKey(Proyecto, related_name='actividades', on_delete=models.PROTECT)
    nombre = models.CharField(max_length=255)
    descripcion = models.TextField()
    total_ejecutado = models.DecimalField(max_digits=20, decimal_places=2, default=0)
    google_folder_id = models.CharField(max_length=255, null=True, blank=True)

    def clean(self):
        # Validación de presupuesto (Top-Down)
        if self.proyecto.linea.tipo == 'INVERSION':
            total_actividades = sum(a.total_ejecutado for a in self.proyecto.actividades.exclude(pk=self.pk))
            if (total_actividades + self.total_ejecutado) > self.proyecto.presupuesto_total:
                raise ValidationError(f"El total ejecutado de las actividades supera el presupuesto total del proyecto ({self.proyecto.presupuesto_total}).")

    def __str__(self):
        return f"{self.proyecto.nombre} - {self.nombre}"

class ActividadEvidencia(BaseModel):
    TIPO_CHOICES = [('ARCHIVO', 'Archivo'), ('ENLACE', 'Enlace')]
    
    actividad = models.ForeignKey(Actividad, related_name='evidencias', on_delete=models.PROTECT)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    nombre = models.CharField(max_length=255)
    
    # Campo para Google Drive
    google_file_id = models.CharField(max_length=255, null=True, blank=True)
    url_evidencia = models.URLField(max_length=500) 
    
    def clean(self):
        if self.tipo == 'ENLACE' and not self.url_evidencia:
            raise ValidationError({'url_evidencia': "La URL es obligatoria para evidencias de tipo ENLACE."})

    def __str__(self):
        return f"{self.actividad.nombre} - {self.nombre}"