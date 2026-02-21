Épica 3: Gestión Integral de Proyectos (Core)

HU 3.1: Creación y Ficha Dinámica del Proyecto
Como Responsable de Proyecto o Administrador,
Quiero registrar la ficha técnica de un proyecto, y que el formulario se adapte al tipo de Línea Estratégica seleccionada,
Para garantizar que solo se exija información financiera a los proyectos de inversión y se visibilicen las alianzas en los proyectos estratégicos.

Criterios de Aceptación:

Selección de Origen: Al iniciar la creación de un proyecto, el sistema debe obligar a seleccionar una Línea Estratégica y una Vigencia activa.

Comportamiento Dinámico - Tipo ESTRATEGIA: Si la línea seleccionada es de tipo "Estrategia":

El sistema debe ocultar toda la sección financiera (Apropiación, Adición, BPIN, Código PI, Fuente de Recursos).

El campo "Entidad Aliada" debe volverse visible y estrictamente obligatorio (seleccionable desde el catálogo de entidades).

Comportamiento Dinámico - Tipo INVERSIÓN: Si la línea seleccionada es de tipo "Inversión":

El campo "Entidad Aliada" pasa a ser opcional.

Se debe habilitar un campo obligatorio llamado "Fuente de Recursos" con las opciones: POAI o REGALÍAS.

Se habilitan los campos de códigos de proyecto con validación de longitud estricta: Código BPIN (debe tener exactamente 13 caracteres) y Código PI (debe tener exactamente 6 caracteres).

Roles Operativos: Todo proyecto, sin importar su tipo, debe exigir la asignación de un usuario con rol RESPONSABLE_PROYECTO y un usuario con rol APOYO_TECNICO.

HU 3.2: Gestión Financiera y Vistas Calculadas (Solo Inversión)
Como Responsable de Proyecto,
Quiero registrar y visualizar el presupuesto asignado a mi proyecto de inversión,
Para tener control sobre la apropiación definitiva y compararla contra la ejecución real operativa.

Criterios de Aceptación:

Condición de Acceso: Esta pestaña o sección solo debe estar visible para proyectos clasificados bajo una línea de "INVERSIÓN".

Campos Base: El sistema permitirá ingresar valores numéricos (DECIMAL) para la Apropiación Definitiva y las Adiciones.

Presupuesto Total Calculado: El sistema debe sumar automáticamente en pantalla (Apropiación Definitiva + Adiciones) = Presupuesto Total.

Cruce de Ejecución Operativa (Vista SQL): El dashboard del proyecto debe consumir la vista vw_proyecto_finanzas para mostrar en tiempo real la "Diferencia Apropiación vs Ejecución" (restando la suma del costo de las actividades operativas) y mostrar el "% de Ejecución Financiera". El usuario no debe digitar estos valores; el sistema los calcula.

HU 3.3: Vinculación a Metas Estratégicas (Programadas)
Como Responsable de Proyecto,
Quiero asociar mi proyecto a las Metas de Resultado (MR) y Metas de Producto (MP) del Plan de Desarrollo,
Para justificar a qué objetivos institucionales le está apuntando el esfuerzo y los recursos del proyecto.

Criterios de Aceptación:

Filtro Inteligente: Al momento de asociar una meta al proyecto, el buscador solo debe mostrarle al usuario las Metas (MR o MP) que tengan un "Valor Programado" registrado para la vigencia actual (HU 2.2). No debe mostrar metas de años anteriores o cerrados.

Relación Múltiple: El sistema debe permitir que un solo proyecto le tribute o se asocie a más de una meta, registrando internamente la tabla puente proyecto_meta.

Catálogo de Entidades Aliadas (Dependencia HU 3.1): El sistema debe contar con un mantenedor (CRUD) básico accesible por el ADMIN para crear y editar los nombres de las organizaciones externas en la tabla entidad_aliada (ej. "SENA", "Caja de Compensación", "Ministerio TIC"), para que puedan ser seleccionadas en los proyectos de Estrategia.