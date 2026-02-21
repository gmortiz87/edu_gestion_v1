Épica 4: Ejecución Operativa y Control Presupuestal (Actividades)
HU 4.1: Creación de Actividades y Control de Tope Financiero
Como Responsable de Proyecto o Apoyo Técnico,
Quiero desglosar mi proyecto en Actividades y asignarles un presupuesto específico,
Para planificar la ejecución operativa garantizando que no se supere el techo financiero aprobado para el proyecto.

Criterios de Aceptación:

Datos Base de la Actividad: El formulario debe exigir: Nombre, Descripción, Fecha de Inicio, Fecha de Fin, Componente PAM (texto), y Actor Dirigido (texto).

Comportamiento Dinámico (Estrategia vs. Inversión): * Si el proyecto pertenece a una línea de "ESTRATEGIA", el campo de presupuesto (total_ejecutado) debe estar oculto y no se realizan validaciones financieras.

Si el proyecto es de "INVERSIÓN", el campo total_ejecutado es obligatorio.

Visibilidad de Saldos (UI): Al abrir el formulario de creación/edición de una actividad (en proyectos de inversión), la interfaz debe mostrar un recuadro informativo estático con el Presupuesto Total del Proyecto y el Saldo Disponible (calculado desde la vista vw_proyecto_finanzas).

Validación de Tope Presupuestal (Regla de Oro): Al intentar guardar la actividad, el sistema debe validar que el total_ejecutado ingresado no sea mayor al Saldo Disponible del proyecto. Si lo supera, debe bloquear el guardado y mostrar el error: "Fondos insuficientes. El valor de la actividad supera el saldo disponible del proyecto."

Dotación Inicial: Habilitar un check (entrega_dotacion). Si es "SÍ", exigir un texto descriptivo de los bienes a entregar.

HU 4.2: Reporte de Avance Físico Periódico
Como Apoyo Técnico,
Quiero registrar el porcentaje de avance físico de una actividad en diferentes fechas de corte,
Para mantener un historial auditable del trabajo de campo realizado a lo largo del tiempo.

Criterios de Aceptación:

Registro de Corte: En el detalle de la actividad, el usuario debe poder agregar un "Nuevo Avance" registrando: Fecha de corte, Porcentaje (número de 0 a 100), y Descripción/Justificación.

Validación de Rango y Unicidad: El sistema debe impedir (CHECK constraint) ingresar un porcentaje fuera del rango 0-100. Además, no debe permitir dos registros de avance con la misma fecha de corte para la misma actividad.

Línea de Tiempo (Historial): El sistema debe mostrar el historial de todos los avances registrados, ordenados por fecha de corte de manera descendente.

Auditoría de Registro: Cada registro debe almacenar internamente el usuario que lo reportó y el timestamp exacto de la operación en la base de datos.

HU 4.3: Repositorio Validado de Evidencias (Soportes Operativos)
Como Apoyo Técnico,
Quiero adjuntar archivos o enlaces como evidencia de la ejecución de una actividad,
Para respaldar el avance físico reportado y el presupuesto consumido ante entes de control.

Criterios de Aceptación:

Tipificación de Evidencia: El formulario debe obligar a elegir el tipo de soporte: ARCHIVO o ENLACE. Ambos requieren un Nombre y una Descripción.

Validación Dinámica de ENLACE: Si es un enlace, se oculta la subida de archivos y se exige una URL válida (con formato HTTP/HTTPS).

Validación Dinámica de ARCHIVO: Si es archivo, se habilita la zona de carga. El sistema debe validar el peso máximo permitido (ej. 10MB) y restringir los formatos seguros (PDF, JPG, PNG, Excel/Word).

Integridad Referencial: El backend debe asegurar que se cumpla la restricción estructural de la base de datos (ck_evidencia_tipo), garantizando que no se guarden enlaces vacíos ni archivos sin ruta física.

Nota Técnica para el equipo de desarrollo: Para la HU 4.1, la validación del "Tope Presupuestal" debe hacerse obligatoriamente en el Backend (en el servicio o controlador que maneja el POST/PUT de la actividad) consultando la vista vw_proyecto_finanzas justo antes de hacer el INSERT/UPDATE, para evitar problemas de concurrencia si dos usuarios intentan crear actividades al mismo tiempo.