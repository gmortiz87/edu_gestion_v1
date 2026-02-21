Épica 1: Estructura de Gobierno y Catálogos Maestros
HU 1.1: Gestión del Plan de Desarrollo y Líneas Estratégicas
Como Administrador del sistema (ADMIN),
Quiero registrar el Plan de Desarrollo (cuatrienio) y asociarle sus respectivas Líneas Estratégicas,
Para establecer la visión a largo plazo del gobierno y agrupar la planeación sin mezclarla con administraciones anteriores o futuras.

Criterios de Aceptación:

Creación del Plan: El sistema debe permitir crear un Plan de Desarrollo ingresando un Nombre (ej. "Plan de Desarrollo Cali 2024-2027"), Año de Inicio y Año de Fin.

Gestión de Líneas: Dentro de un Plan de Desarrollo específico, el ADMIN debe poder crear Líneas Estratégicas ingresando un Código único (ej. "LE-01"), un Nombre y una Descripción.

Restricción de Fechas: El sistema debe validar que el "Año de Fin" sea estrictamente mayor que el "Año de Inicio".

Protección de Datos (Soft Delete): No se debe permitir la eliminación física de un Plan o Línea si ya tiene metas o proyectos asociados. En su lugar, el sistema permitirá cambiar su estado a "Inactivo" para que no aparezca en las opciones de nuevos registros.

HU 1.2: Gestión de Vigencias Anuales (POAI)
Como Administrador del sistema (ADMIN),
Quiero aperturar y cerrar Vigencias (años fiscales),
Para controlar en qué año se está ejecutando el presupuesto y la programación de las metas (POAI).

Criterios de Aceptación:

Registro de Vigencia: El sistema debe permitir registrar un año (ej. 2025). Este año debe ser único a nivel de base de datos.

Estados de la Vigencia: Al crearse, la vigencia tomará el estado "ACTIVA" por defecto. El ADMIN podrá cambiar el estado a "CERRADA".

Regla de Negocio (Cierre): Si una vigencia está "CERRADA", el sistema (en los módulos operativos) no debe permitir crear nuevos proyectos ni registrar nuevos avances financieros/operativos para ese año, protegiendo así el cierre contable.

Visualización: Debe existir una tabla o lista que muestre todas las vigencias ordenadas de forma descendente (del año más reciente al más antiguo).

HU 1.3: Directorio Geográfico y de Instituciones Educativas (IE)
Como Administrador del sistema (ADMIN),
Quiero administrar el directorio oficial de Instituciones Educativas y su ubicación geográfica,
Para garantizar que los beneficiarios operativos se registren sobre sedes reales y oficiales del Ministerio de Educación.

Criterios de Aceptación:

Catálogo Geográfico: El sistema debe contar con los catálogos precargados de Departamentos y Municipios (con su respectiva relación jerárquica).

Creación/Edición de IE: El formulario para gestionar una IE debe solicitar:

Nombre de la Institución (Obligatorio).

Municipio al que pertenece (Lista desplegable dependiente del Departamento).

Código DANE (Obligatorio).

Validación DANE: El sistema debe validar en tiempo real que el Código DANE ingresado no exista ya en otra IE registrada (Unicidad estricta).

Buscador Institucional: La vista principal de este módulo debe incluir una barra de búsqueda que permita filtrar la tabla por Código DANE o coincidencia de Nombre.

HU 1.4: Configuración de Atributos Dinámicos de Beneficio (EAV)
Como Administrador del sistema (ADMIN),
Quiero crear campos personalizados (Atributos Dinámicos) y asociarlos a Líneas Estratégicas específicas,
Para capturar variables operativas que dependen de la naturaleza del proyecto (ej. conectividad, infraestructura, dotación) sin requerir modificaciones en el código fuente.

Criterios de Aceptación:

Creación del Atributo Maestro: El ADMIN debe poder crear un atributo definiendo:

Código interno (ej. num_tablets).

Nombre visible (ej. "Número de Tablets Entregadas").

Tipo de dato (Lista cerrada: INT, DECIMAL, BOOL, TEXT, ENUM/Lista de opciones).

Unidad de medida (Opcional).

Asignación a la Línea: El sistema debe permitir seleccionar una Línea Estratégica y habilitar/vincular qué atributos le aplican, definiendo si su diligenciamiento será "Obligatorio" u "Opcional".

Ordenamiento: El ADMIN debe poder definir el "Orden de aparición" (1, 2, 3...) del atributo para controlar cómo se renderizará posteriormente en las pantallas operativas.

Inactivación Segura: Si un atributo ya no se va a usar, el sistema debe permitir marcarlo como Activo = FALSE. Esto evitará que se solicite en nuevos registros de beneficiarios, pero mantendrá intacto el histórico de los datos ya capturados.

Nota Técnica para el líder de desarrollo: Para la HU 1.1, se debe ajustar el script SQL original creando una tabla plan_desarrollo y agregando el id_plan como llave foránea en linea_estrategica, reemplazando el diseño inicial para cumplir con este nuevo requerimiento estructural.