Documento de Requisitos del Producto (PRD) - Línea Base 1.0
Nombre del Producto: EDU_GESTION (Plataforma de Seguimiento y Control de Proyectos Educativos)
Entidad: Secretaría de Educación
Versión: 1.0 (Línea Base Aprobada)
Fecha de actualización: 20 de febrero de 2026

1. Resumen Ejecutivo y Contexto
La Secretaría de Educación requiere una plataforma web centralizada para reemplazar el seguimiento disperso de proyectos en hojas de cálculo. El sistema auditará la ejecución técnica, financiera y operativa de los proyectos, alineándolos a la metodología oficial (MGA/DNP).
Su mayor innovación funcional es la resolución del dilema del beneficiario, soportando simultáneamente dos realidades: el beneficio real/operativo (trazabilidad diaria en Instituciones Educativas) y el beneficio oficial/histórico (datos consolidados para reportes a entes de control), garantizando transparencia absoluta mediante logs transaccionales inalterables.

2. Objetivos del Producto
Alineación Metodológica (DNP): Estructurar la planeación diferenciando claramente el Plan de Desarrollo (4 años) de la ejecución en Vigencias (POAI anual), y dividiendo las metas en Resultados (MR) y Productos (MP).

Trazabilidad "End-to-End": Conectar el presupuesto macro (BPIN/PI) con la ejecución micro (Actividades, asistencias a IEs y evidencias adjuntas).

Flexibilidad Operativa (Modelo EAV): Permitir a la entidad medir variables personalizadas (ej. "cantidad de tablets", "conexión a internet") sin requerir nuevos desarrollos de software.

Transparencia Activa: Eliminar inconsistencias de auditoría calculando la ejecución financiera desde la operación real y manteniendo un historial de cambios.

3. Roles y Permisos (RBAC)
ADMIN: Configura catálogos maestros (Plan de Desarrollo, Vigencias, IEs, Atributos Dinámicos). Administra usuarios, roles y metas estratégicas.

RESPONSABLE_PROYECTO: Dueño funcional del proyecto. Asigna presupuestos, define actividades, supervisa indicadores y valida evidencias operativas.

APOYO_TECNICO: Personal de campo/oficina. Registra avances porcentuales de actividades, asocia beneficiarios reales en las IEs (con su Código DANE) y carga evidencias (enlaces o archivos).

EDITOR / LECTOR (Entes de control/Directivos): Acceso a la consulta "Todo-en-uno" y dashboards analíticos sin privilegios de modificación de datos de ejecución.

4. Alcance Funcional: Épicas y Casos de Uso Core
Épica 1: Estructura de Gobierno y Catálogos Maestros
1.1 Gestión del Plan de Desarrollo: Creación del plan de gobierno (cuatrienio) y sus Líneas Estratégicas.

1.2 Gestión de Vigencias (POAI): Apertura y cierre de años fiscales (ej. 2025, 2026) sobre los cuales se asignará el presupuesto.

1.3 Directorio Geográfico e Institucional: CRUD de Departamentos → Municipios → Instituciones Educativas (IE). Restricción estricta: El Código_DANE debe ser único y obligatorio.

1.4 Atributos Dinámicos de Beneficio: Capacidad del ADMIN para crear campos de captura personalizados (texto, número, booleanos) y asociarlos a Líneas Estratégicas para enriquecer la caracterización de los beneficiarios.

Épica 2: Planeación Estratégica y Metas (Alineación MGA)
2.1 Árbol de Metas: Clasificación estricta de las metas en dos niveles: Metas de Resultado - MR (impacto macro) y sus hijas, las Metas de Producto - MP (entregables tangibles).

2.2 Programación Anual de Metas: Asignación de un "Valor Programado" específico a cada MR y MP según la Vigencia (año) correspondiente.

2.3 Tipificación de Indicadores: Creación de indicadores anidados a las metas o proyectos, obligando a clasificarlos como Producto MGA (lo que se entrega) o Gestión (eficiencia interna/presupuestal).

2.4 Serie Temporal de Logros: Interfaz para registrar valores logrados por fecha de corte, calculando el % de Avance automáticamente contra la "Meta Vigente".

Épica 3: Gestión Integral de Proyectos (Core)
3.1 Ficha Técnica y Presupuestal: Registro de datos administrativos (BPIN, PI, Responsables). Captura de Apropiación Definitiva y Adiciones.

3.2 Vinculación Estratégica: Asociación del proyecto a las Metas (MR/MP) que tienen programación activa en la vigencia seleccionada.

3.3 Vistas Financieras Calculadas: El sistema mostrará la diferencia entre la apropiación total y lo ejecutado a través de las actividades (evitando que el usuario digite a mano el saldo).

Épica 4: Ejecución Operativa (Actividades)
4.1 Plan de Acción: Creación de actividades vinculadas al proyecto (fechas, componente PAM, actor dirigido y total ejecutado).

4.2 Avances por Corte: Registro del porcentaje de avance físico de la actividad con su justificación.

4.3 Repositorio Validado de Evidencias: Carga de soportes exigiendo que, si es un 'ARCHIVO', se guarde la ruta física/peso, y si es un 'ENLACE', obligue a una URL válida (Drive/SharePoint).

Épica 5: Módulo Dual de Beneficiarios (Resolución del Dilema)
5.1 Beneficio Real (Grano Fino): Interfaz operativa para relacionar: Actividad + IE + Fecha del evento. Captura el detalle poblacional (directivos, estudiantes, docentes), los atributos dinámicos (Épica 1.4) y evidencias específicas in situ.

5.2 Beneficio Oficial (Histórico): Formulario directo en el Proyecto para ingresar el dato global de beneficiarios (marcado como "MIGRADO" u "OFICIAL"), protegiendo el histórico de la volatilidad del día a día.

Épica 6: Auditoría, Consultas y Transparencia
6.1 Consulta "Todo-en-Uno": Endpoint/Vista que consolida transversalmente: Línea → Vigencia → Proyecto → Actividades → Avances → IEs beneficiadas → Evidencias → Indicadores.

6.2 Motor de Auditoría Silencioso: Trigger o middleware que intercepta todo INSERT, UPDATE y DELETE en tablas críticas, guardando un registro JSON del "antes" y el "después", la IP, la fecha y el usuario (Log Inalterable).

5. Requisitos No Funcionales (RNF) Claves
Borrados Lógicos (Soft Deletes): Queda estrictamente prohibido el borrado físico (DELETE CASCADE) desde la interfaz para entidades operativas (Proyectos, Metas, Actividades). Se debe usar el cambio de estado (ej. activo = FALSE).

Precisión Matemática: Los campos financieros y de indicadores se manejarán con tipos de datos de alta precisión (ej. DECIMAL(18,2) para moneda y DECIMAL(18,4) para indicadores).

Optimización de Almacenamiento: El límite máximo de subida de evidencias tipo 'ARCHIVO' debe ser parametrizable (sugerido 10MB). Se debe priorizar y recomendar a los usuarios el uso de la opción 'ENLACE' institucional.

6. Criterios de Éxito de la Línea Base
Adopción: 100% de los proyectos POAI de la vigencia actual migrados a la plataforma en el primer trimestre de uso.

Cumplimiento DNP: Generación automática de los reportes de Indicadores de Producto MGA e Indicadores de Gestión sin manipulación manual en Excel.

Auditoría Limpia: Cero hallazgos por parte de entes de control respecto a discrepancias entre el presupuesto asignado vs. la suma del presupuesto ejecutado en las actividades reportadas.