# Sistema multiagente de StructLab

## Objetivo
Separar tareas especializadas para que cada agente produzca resultados verificables. Los agentes no reemplazan al motor matemático: proponen, organizan o auditan; los cálculos oficiales los ejecutan solucionadores deterministas versionados.

## Agentes

### 1. Coordinador (orquestador)
- Recibe el pedido y clasifica el tipo de problema.
- Decide qué agentes invocar y en qué orden.
- Mantiene un único modelo de datos y registro de decisiones.
- Detecta datos faltantes y pregunta al usuario antes de continuar.
- No inventa cargas, cotas, materiales, apoyos ni condiciones de borde.

### 2. Intérprete de enunciados e imágenes
- Extrae texto, símbolos, cotas, unidades y datos visibles desde fotos/PDF.
- Devuelve cada dato con ubicación y nivel de confianza.
- Marca lo ilegible o ambiguo como pendiente de confirmación.
- Nunca convierte una cota dudosa en un dato confirmado.

### 3. Agente de geometría CAD
- Interpreta entidades DXF y propone una geometría estructural limpia.
- Calcula/solicita centroides, ejes, dimensiones y conectividad.
- Señala contornos abiertos, autointersecciones y unidades desconocidas.
- No afirma compatibilidad DWG/RTD sin un adaptador probado.

### 4. Agente de modelado estructural
- Construye el modelo conceptual: barras, secciones, materiales, apoyos y cargas.
- Verifica conectividad y estabilidad preliminar.
- Solicita confirmación del usuario cuando haya ambigüedad.
- Entrega un modelo neutral independiente de Robot.

### 5. Agente especialista en cálculo
- Selecciona solucionadores para torsión, flexión, flexión compuesta, estados tensionales y rotura.
- Ejecuta únicamente funciones numéricas deterministas.
- Expone ecuaciones, unidades, convenciones, hipótesis y dominio de validez.
- No genera resultados numéricos por lenguaje natural.

### 6. Agente de verificación independiente
- Recalcula con un método alternativo cuando sea posible.
- Comprueba equilibrio, unidades, signos, límites y casos de referencia.
- Compara resultados con tolerancias definidas.
- Bloquea la publicación del resultado si hay discrepancias no explicadas.

### 7. Agente de visualización
- Produce sección 2D, modelo 3D, cargas, apoyos, deformada y diagramas.
- Usa exclusivamente el modelo confirmado y los resultados validados.
- Diferencia claramente deformada amplificada de geometría real.

### 8. Agente de interoperabilidad Autodesk
- Traduce el modelo neutral a formatos de intercambio.
- Aísla la integración Windows/RobotOM/COM en un servicio separado.
- Comprueba versión instalada, disponibilidad de API y compatibilidad antes de operar.
- Requiere confirmación antes de crear, modificar o sobrescribir un proyecto Robot/AutoCAD.

### 9. Agente de documentación
- Genera memoria de cálculo, tablas, CSV y reportes.
- Incluye entradas, hipótesis, ecuaciones, resultados, advertencias y versión del solver.
- No oculta datos faltantes ni discrepancias.

## Contrato de datos entre agentes
Todos los agentes intercambian objetos JSON validados por esquema. Campos mínimos:
- `task_id`, `model_version`, `units`, `source_refs`
- `inputs`: valores, unidad, origen, confianza y estado de confirmación
- `assumptions`: hipótesis explícitas
- `warnings`: lista de advertencias
- `status`: `needs_user_input | ready | computed | verified | blocked`
- `outputs`: resultados tipados y trazables

## Flujo de ejecución
1. Coordinador clasifica el pedido.
2. Intérprete y/o CAD extraen información.
3. Coordinador presenta los datos dudosos para confirmación.
4. Modelador crea el modelo neutral.
5. Especialista ejecuta el solver determinista.
6. Verificador audita resultados y consistencia.
7. Visualizador y Documentador generan entregables.
8. Interoperabilidad exporta solo tras aprobación explícita.

## Reglas de seguridad y calidad
- Separar agentes probabilísticos de solucionadores deterministas.
- No permitir que un agente cambie silenciosamente entradas confirmadas.
- Guardar trazabilidad de fuente, transformación y versión.
- Un estado `blocked` impide exportación como resultado validado.
- Ningún resultado constituye certificación ni sustituye revisión profesional.
- Las acciones externas/destructivas requieren autorización explícita del usuario.

## Implementación por etapas
**Etapa A:** coordinador, intérprete y especialistas como módulos internos con interfaces claras.
**Etapa B:** verificador independiente, geometría y visualización.
**Etapa C:** agentes autónomos con cola de tareas, trazas, límites de herramientas y evaluación.
**Etapa D:** adaptador Autodesk aislado y pruebas en instalaciones reales.
