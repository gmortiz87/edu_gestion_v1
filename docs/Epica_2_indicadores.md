Épica 2: Planeación Estratégica y Metas (Alineación MGA)
HU 2.1: Creación del Árbol de Metas (Resultados y Productos)
Como Administrador del sistema (ADMIN) o Formulador,
Quiero crear Metas de Resultado (MR) y anidarles sus respectivas Metas de Producto (MP) vinculadas a una Línea Estratégica,
Para estructurar la planeación del cuatrienio siguiendo la metodología oficial de formulación de proyectos.

Criterios de Aceptación:

Tipificación Obligatoria: Al crear una meta, el sistema debe exigir que el usuario seleccione el Tipo de Meta: "Meta de Resultado (MR)" o "Meta de Producto (MP)".

Jerarquía (Padre-Hijo): Si el usuario selecciona "Meta de Producto (MP)", el formulario debe mostrar un campo obligatorio adicional para seleccionar a qué "Meta de Resultado (MR)" pertenece.

Datos de la Meta: El formulario debe capturar: Línea Estratégica (a la que pertenece), Código (único, ej. "MR24010"), y Descripción (Nombre de la meta).

Visualización en Árbol: La tabla principal de este módulo debe permitir una vista anidada (tipo acordeón), donde se listen las MR y, al hacer clic en una de ellas, se desplieguen visualmente las MP que tiene asociadas por debajo.

HU 2.2: Programación Anual de la Meta (Por Vigencia)
Como Administrador del sistema (ADMIN) o Formulador,
Quiero asignar un "Valor Programado" a una meta (MR o MP) para una Vigencia específica,
Para definir la porción cuantitativa de esa meta que se espera cumplir en un año fiscal particular (POAI).

Criterios de Aceptación:

Asignación Anual: El usuario debe poder seleccionar una Meta previamente creada (MR o MP), seleccionar una Vigencia que esté en estado "ACTIVA", e ingresar el Valor Programado (campo numérico que soporte hasta 4 decimales).

Validación de Unicidad: El sistema debe arrojar un error y bloquear el guardado si se intenta programar dos veces la misma Meta para la misma Vigencia.

Edición Restringida: Si la vigencia ya se encuentra "CERRADA", el sistema no debe permitir modificar el Valor Programado de la meta para ese año, protegiendo los datos históricos.

HU 2.3: Configuración y Tipificación de Indicadores (MGA y Gestión)
Como Administrador del sistema (ADMIN) o Formulador,
Quiero crear indicadores y clasificarlos como "Producto MGA" o "Gestión",
Para medir matemáticamente tanto la entrega del bien/servicio final como la eficiencia operativa del proyecto.

Criterios de Aceptación:

Clasificación del Indicador: Al crear un indicador asociado a una Meta/Proyecto, el formulario debe obligar a seleccionar el "Tipo de Indicador": Producto MGA o Gestión.

Configuración de Variables: Se deben capturar los campos obligatorios: Código (único), Nombre del Indicador, Unidad de Medida, Fórmula de cálculo, y Periodicidad (Mensual, Trimestral, Semestral, Anual).

Meta Vigente del Indicador: El formulario debe incluir un campo numérico llamado "Meta Vigente" que represente el valor numérico objetivo de ese indicador para el año en curso.

Desactivación Lógica: El sistema debe permitir cambiar el estado de un indicador a Inactivo (activo = FALSE) en lugar de borrarlo físicamente.

HU 2.4: Registro de Avances y Serie Temporal (Logros)
Como Responsable de Proyecto,
Quiero registrar el valor numérico logrado de un indicador en una fecha de corte específica,
Para construir una serie temporal que demuestre el avance progresivo y calcule automáticamente el porcentaje de cumplimiento frente a la meta del año.

Criterios de Aceptación:

Ingreso del Logro: El usuario selecciona el indicador y registra: Fecha de corte, Valor Logrado (numérico), y Observación/Justificación (texto opcional).

Cálculo de Porcentaje Automático: Al visualizar el indicador, el sistema debe mostrar una columna calculada de "% de Avance". La fórmula interna será: (Suma de Valores Logrados Registrados / Meta Vigente del Indicador) * 100. (Manejando el caso donde la Meta Vigente sea 0 para evitar errores de división).

Restricción de Fecha: No se debe permitir registrar más de un valor de logro para el mismo indicador en la misma fecha de corte.

Trazabilidad (Auditoría invisible): En la base de datos, cada registro de logro debe guardar automáticamente el ID del usuario logueado que lo registró y el timestamp de creación (registrado_por, creado_en).

Nota Técnica para el equipo de desarrollo: * Para la HU 2.1 y 2.2, recuerden que ajustamos la tabla meta agregándole tipo_meta, id_meta_padre, id_vigencia y valor_programado.

Para la HU 2.3, en la tabla indicador_gestion se usarán los nuevos campos tipo_indicador y meta_vigente.

Para la HU 2.4, el cálculo automático del % de Avance no debe guardarse en duro en la base de datos, sino calcularse al vuelo mediante una Vista SQL (VIEW) o en la capa de servicios (Backend) para evitar desincronizaciones de datos.