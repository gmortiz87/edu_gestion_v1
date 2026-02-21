Épica 6: Auditoría, Consultas y Transparencia
HU 6.1: Motor de Auditoría Transaccional (Log Inalterable)
Como Administrador del sistema (ADMIN) o Ente de Control,
Quiero que el sistema registre automáticamente cualquier modificación en entidades críticas (proyectos, actividades, metas, presupuestos),
Para garantizar la transparencia, trazabilidad y prevenir fraudes o alteraciones no justificadas en la ejecución pública.

Criterios de Aceptación:

Captura Silenciosa (Backend): Toda acción de inserción (INSERT), actualización (UPDATE) o eliminación lógica (DELETE o inactivación) en tablas operativas debe generar automáticamente un registro en la tabla auditoria_evento.

Estructura del Log: El registro de auditoría debe almacenar obligatoriamente:

El usuario que realizó la acción (usuario_id).

La fecha y hora exacta del servidor (fecha_evento).

La acción realizada y la tabla afectada.

Una captura en formato JSON del estado anterior (antes_json) y el estado nuevo (despues_json) del registro.

Inmutabilidad: Por reglas de seguridad a nivel de base de datos/API, ningún usuario (ni siquiera el ADMIN) debe tener permisos para editar o eliminar registros de la tabla de auditoría.

Consulta de Trazabilidad: El ADMIN debe tener una pantalla de consulta donde pueda filtrar el historial de cambios ingresando el código de un proyecto o de una actividad específica.

HU 6.2: Consulta "Todo-en-Uno" (Trazabilidad End-to-End)
Como Lector, Editor o Responsable de Proyecto,
Quiero visualizar o exportar la sábana completa de datos de un proyecto desde su línea estratégica hasta sus evidencias en sitio,
Para responder rápidamente a requerimientos de la Contraloría, Procuraduría o auditorías internas.

Criterios de Aceptación:

Estructura de la Consulta: El sistema debe proveer una vista o endpoint que cruce la información jerárquica: Plan de Desarrollo → Vigencia → Proyecto → Actividades → IE Beneficiadas (con detalle poblacional) → Evidencias.

Consolidación Plana: La salida de esta consulta debe estar desnormalizada (formato tabla plana) para facilitar su lectura horizontal.

Filtros de Búsqueda: El usuario debe poder filtrar esta gran consulta por: Vigencia, Línea Estratégica, Código BPIN, Municipio o Código DANE de la IE.

Exportación a Excel/CSV: El resultado de esta consulta debe poder descargarse en formato .xlsx o .csv para facilitar el análisis de datos externo o la integración con herramientas de visualización.

HU 6.3: Consumo de Vistas Precalculadas (Métricas en Tiempo Real)
Como Lector o Responsable de Proyecto,
Quiero visualizar tarjetas de resumen (KPIs) en el dashboard principal de mi proyecto,
Para conocer el estado de salud financiero y operativo sin necesidad de hacer cálculos manuales.

Criterios de Aceptación:

Métricas Financieras: El frontend debe consumir la vista vw_proyecto_finanzas para mostrar: Presupuesto Total, Total Ejecutado Calculado, Saldo Disponible y el % de Ejecución Financiera.

Métricas de Impacto: El frontend debe consumir la vista vw_beneficiarios_proyecto_resumen para mostrar: Cantidad de IEs Beneficiadas y el consolidado de la población impactada.

Métricas Estratégicas: Mostrar el último valor del % de Avance de los indicadores de Producto MGA y Gestión vinculados al proyecto (calculado en la HU 2.4).

Carga Optimizada: Estos cálculos deben delegarse a la base de datos (mediante las vistas ya diseñadas) para garantizar tiempos de respuesta rápidos al cargar el dashboard.

Notas Técnicas y Arquitectónicas para el Equipo de Desarrollo:
Para la HU 6.1 (Auditoría): La implementación más segura y eficiente de este motor es mediante Triggers en la base de datos o, en su defecto, un Middleware en el backend (ej. interceptores en Prisma/TypeORM o señales en Django) que envuelva la transacción principal. Al almacenar los payloads en formato JSON, el esquema de auditoría no se romperá si a futuro agregamos nuevas columnas a las tablas operativas.

Para la HU 6.2 y 6.3 (Datos y BI): Estas historias preparan el terreno para la Inteligencia de Negocios. Al exponer las vistas precalculadas y la consulta desnormalizada "Todo-en-Uno", la Secretaría de Educación podrá conectar fácilmente herramientas de visualización analítica de forma directa a la base de datos (o a un Data Warehouse derivado) para construir modelos dimensionales complejos, sin afectar el rendimiento transaccional (OLTP) de la aplicación web.