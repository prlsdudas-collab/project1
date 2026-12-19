# StructLab — Estructuras II

Plataforma de asistencia para resolver, verificar y visualizar problemas de ingeniería estructural.

## Objetivo
Convertir en un flujo reproducible ejercicios de torsión, flexión recta y oblicua, flexión compuesta, estados planos de tensión y criterios de rotura. El sistema debe mostrar hipótesis, unidades, desarrollo, resultados y verificaciones; nunca presentar un resultado como diseño certificado.

## Stack propuesto
- Frontend: TypeScript + React + Vite.
- Visualización 3D: Three.js.
- Geometría CAD: DXF primero (ezdxf en servicio Python); evaluar DWG mediante SDK/licencia compatible.
- Motor numérico: Python, NumPy y SciPy.
- API: FastAPI con esquemas Pydantic.
- Persistencia/versionado: GitHub; proyectos locales exportables.
- Integración Robot: adaptador Windows separado usando RobotOM/COM cuando la versión instalada y su API lo permitan. No asumir compatibilidad de formatos nativos sin pruebas.

## Estado
Primera etapa: especificación, prototipo web estático y definición de pruebas de validación.
Ver [arquitectura](./ARCHITECTURE.md) y [plan](./ROADMAP.md).

## Seguridad de ingeniería
Los cálculos deben incluir unidades, convención de signos, hipótesis, dominio de validez y pruebas de referencia. Los resultados son de apoyo académico y deben ser revisados por un profesional antes de cualquier uso constructivo.
