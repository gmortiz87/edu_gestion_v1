Épica 5: Módulo Dual de Beneficiarios (Real vs. Oficial)
HU 5.1: Registro de Beneficio Real (Operativo en Sitio)
Como Apoyo Técnico,
Quiero registrar a qué Institución Educativa (IE) impactó una actividad en una fecha específica, detallando la población atendida,
Para mantener una trazabilidad exacta del trabajo de campo a nivel de sede educativa.

Criterios de Aceptación:

Identificación del Evento: Dentro de una Actividad específica, el usuario debe poder crear un nuevo registro seleccionando la Institución Educativa (mediante buscador por nombre o Código DANE) y la Fecha del Evento.

Control de Duplicidad: El sistema debe impedir estrictamente que se registre la misma IE bajo la misma actividad en la misma fecha (validación de llave única: id_actividad + id_ie + fecha_evento).

Desglose Poblacional: El formulario debe permitir ingresar cantidades numéricas enteras (opcionales, aceptando 0) para: Directivos, Administrativos, Docentes, Estudiantes y Padres de Familia.

Detalle Técnico y Dotación: El sistema debe incluir checkboxes para "Recibió Asistencia Técnica" y "Recibió Dotación". Si se marcan, se deben desplegar campos de texto para detallar la Modalidad y la Dotación Recibida, respectivamente.

HU 5.2: Captura de Atributos Dinámicos de Beneficio (EAV)
Como Apoyo Técnico,
Quiero diligenciar variables específicas que dependen de la Línea Estratégica al registrar un beneficio en una IE,
Para enriquecer la caracterización del impacto sin depender de campos estáticos estándar.

Criterios de Aceptación:

Renderizado Dinámico: Al abrir el formulario de la HU 5.1, el frontend debe consultar qué Atributos Dinámicos están configurados para la Línea Estratégica de ese proyecto (configurados en la HU 1.4).

Generación de Interfaz: El sistema debe renderizar automáticamente estos campos extra respetando su tipo de dato (ej. input numérico para tipo INT, checkbox para BOOL, o selector para ENUM).

Validación de Obligatoriedad: El sistema debe validar antes de guardar si el Administrador marcó alguno de estos atributos dinámicos como "Requerido".

Almacenamiento Desacoplado: Los valores ingresados deben guardarse correctamente en la tabla pivote de valores (beneficio_atributo_valor), enlazados al beneficio principal.

HU 5.3: Carga de Evidencias por Beneficio (Soportes in situ)
Como Apoyo Técnico,
Quiero adjuntar planillas de asistencia, actas o fotografías específicas de mi visita a una IE,
Para respaldar documentalmente que el beneficio real fue entregado en esa sede.

Criterios de Aceptación:

Tipificación de Soporte: El usuario debe seleccionar si la evidencia es un ARCHIVO físico (con validación de peso y extensión) o un ENLACE (URL de validación estricta).

Independencia Documental: Estas evidencias deben quedar atadas exclusivamente a la visita de esa IE (beneficio_actividad_ie), y no a la Actividad general, permitiendo auditorías granulares (ej. ver el acta de entrega firmada específicamente por el rector de la IE "San José").

HU 5.4: Registro de Beneficiarios Oficiales / Históricos (Dato Consolidado)
Como Responsable de Proyecto o Administrador,
Quiero registrar el número total de beneficiarios de un proyecto en una fecha de corte, de forma independiente a las actividades,
Para migrar información histórica de vigencias anteriores o reportar cifras oficiales que aún no se han desglosado a nivel operativo.

Criterios de Aceptación:

Independencia Operativa: Este registro se realiza directamente en la ficha del Proyecto, sin requerir la creación previa de Actividades ni la selección de Instituciones Educativas.

Datos del Reporte: El formulario exige una Fecha de Reporte y permite ingresar el Total de Beneficiarios, así como su desglose (Directivos, Estudiantes, etc.).

Clasificación de Fuente: Es estrictamente obligatorio que el usuario clasifique este dato seleccionando la Fuente: MIGRADO (si proviene de sistemas antiguos o Excels pasados) u OFICIAL (si es un dato certificado por una entidad).

Validación de Integridad: Solo se permite un único reporte oficial/migrado por proyecto en una misma fecha (validación uq_bpo_proy_fecha).

Nota Técnica para el equipo de desarrollo: Este módulo requiere un manejo cuidadoso de las transacciones (ACID). Especialmente en las HU 5.1 y 5.2, la creación del registro base en beneficio_actividad_ie y la inserción múltiple en beneficio_atributo_valor (para los campos dinámicos) deben ejecutarse bajo un único bloque transaccional (BEGIN ... COMMIT). Esto es vital para asegurar la consistencia del modelo dimensional cuando estos datos fluyan hacia las vistas analíticas, garantizando que un fallo en la red no deje un beneficio registrado sin sus atributos correspondientes.