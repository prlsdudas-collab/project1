# Arquitectura inicial

## Flujo principal
1. Entrada: texto, foto, PDF, DXF y, en una etapa posterior, formatos de Robot.
2. Interpretación: extracción asistida de geometría, apoyos, cargas, materiales y unidades.
3. Confirmación: el usuario valida un modelo estructural editable antes de calcular.
4. Cálculo: solucionadores deterministas con entradas/salidas tipadas.
5. Verificación: equilibrio, compatibilidad, convergencia cuando corresponda y comparación con casos analíticos.
6. Resultados: desarrollo paso a paso, diagramas, sección 2D y modelo 3D.
7. Exportación: informe PDF/CSV y DXF; adaptador Robot en una fase independiente.

## Módulos
- section-properties: áreas, centroides, inercias, productos de inercia, módulo resistente y núcleo central.
- torsion: torsión circular, Saint-Venant para secciones aplicables y pared delgada/Bredt-Batho.
- stress-state: transformación de tensiones, principales y círculo de Mohr.
- failure: Rankine, Tresca, von Mises y Mohr/Coulomb con límites de aplicabilidad explícitos.
- beam-analysis: esfuerzos internos, deformaciones y estructuras isostáticas; hiperestáticas después de validar el solver.
- geometry-io: DXF de entrada/salida y geometría 2D/3D.
- document-intake: OCR/visión con confirmación humana obligatoria de cotas y cargas.
- multi-agent: coordinación de especialistas, verificación independiente y trazabilidad (ver AGENTS.md).

## Reglas técnicas
- Unidades SI internas; conversión explícita en la interfaz.
- Convención de signos documentada y visible.
- Cada solucionador devuelve: datos, hipótesis, ecuaciones, pasos, resultados, unidades, advertencias y versión.
- No inferir cotas ocultas ni completar cargas ambiguas sin pedir confirmación.
- Los modelos importados nunca se ejecutan ni sobrescriben sin revisión del usuario.
- Los agentes probabilísticos nunca sustituyen a los solucionadores deterministas.
- Ningún resultado se publica como verificado sin auditoría independiente.

## Integración Autodesk
La integración con Robot Structural Analysis Professional 2027 debe verificarse en una instalación real de Windows: disponibilidad de RobotOM/COM, documentación/API de esa versión, referencias instaladas y formatos de intercambio. CAD se inicia con DXF; DWG requiere validar SDK o automatización de AutoCAD y licencias. No prometer escritura/lectura nativa RTD hasta completar pruebas.
