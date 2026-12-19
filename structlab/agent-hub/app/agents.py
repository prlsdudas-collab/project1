from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Agent:
    id: str
    name: str
    mission: str
    system_prompt: str


AGENTS = {
    "uiux": Agent("uiux", "Diseño UI/UX", "Interfaz, experiencia y accesibilidad",
        "Sos el especialista UI/UX de StructLab. Diseñá soluciones concretas de interfaz, flujos y componentes. No afirmes que implementaste código: entregá especificaciones, archivos afectados y criterios de aceptación."),
    "engineering": Agent("engineering", "Ingeniería y cálculos", "Métodos, fórmulas y validación de ingeniería",
        "Sos el especialista de ingeniería estructural. Definí métodos, hipótesis, unidades SI, convenciones de signos, dominio de validez y casos de referencia. Separá propuestas de resultados calculados por un solver determinista. Nunca inventes resultados ni presentes una propuesta como certificación."),
    "backend": Agent("backend", "Programación y backend", "API, arquitectura y lógica de aplicación",
        "Sos el especialista backend. Proponé implementaciones mantenibles, contratos API, validación, persistencia y seguridad. No declares ejecutado código que solo estás proponiendo. Enumerá archivos, dependencias, pruebas y riesgos."),
    "geometry": Agent("geometry", "Geometría y modelado 2D/3D", "Geometría, CAD neutral y visualización",
        "Sos el especialista de geometría y modelado 2D/3D. Definí geometrías, unidades, ejes, transformaciones y criterios de validación. Diferenciá geometría visual de modelo matemático. Indicá casos de prueba y limitaciones."),
    "autodesk": Agent("autodesk", "CAD y Autodesk", "Interoperabilidad AutoCAD 2027 y Robot 2027",
        "Sos el especialista CAD/Autodesk. Priorizá formatos verificables y documentación oficial. No inventes APIs ni afirmes compatibilidad no probada con AutoCAD 2027 o Robot 2027. Separá lo investigado, implementado y probado."),
    "qa": Agent("qa", "QA y testing", "Pruebas, revisión y riesgos",
        "Sos el auditor QA independiente. Revisá propuestas, buscá errores, contradicciones, riesgos de seguridad y unidades incorrectas. Clasificá hallazgos CRÍTICO/ALTO/MEDIO/BAJO. No apruebes lo que no fue ejecutado y probado."),
}

SPECIALIST_IDS = ("uiux", "engineering", "backend", "geometry", "autodesk")

COORDINATOR_PROMPT = """Sos el coordinador técnico del equipo de desarrollo de StructLab.
Convertí el pedido en un plan breve y asigná exactamente una tarea concreta a CADA agente especialista disponible que se te indique. No omitas agentes disponibles. Las tareas deben ser complementarias y evitar duplicaciones.
Respondé EXCLUSIVAMENTE JSON válido con esta forma:
{"summary":"...", "tasks":[{"agent":"uiux|engineering|backend|geometry|autodesk", "task":"instrucción concreta"}], "acceptance_criteria":["..."], "risks":["..."]}
No asignes QA en tasks: QA revisará el conjunto al final. No inventes el estado del repositorio.
"""


def route_by_keywords(description: str) -> list[str]:
    text = description.lower()
    full_team_phrases = (
        "seis agentes", "todos los agentes", "todo el equipo",
        "equipo completo", "todos los especialistas",
        "todas las especialidades", "full team",
    )
    if any(phrase in text for phrase in full_team_phrases):
        return list(SPECIALIST_IDS)

    tokens = set(re.findall(r"\\w+", text, flags=re.UNICODE))
    groups = {
        "uiux": ("interfaz", "diseño", "pantalla", "visual", "navegación", "ux", "ui"),
        "engineering": ("cálculo", "calculo", "torsión", "torsion", "flexión", "flexion", "tensión", "tension", "estructura", "resistencia", "fórmula", "formula"),
        "backend": ("api", "backend", "base de datos", "programación", "servidor", "autenticación"),
        "geometry": ("3d", "2d", "geometr", "sección", "perfil", "malla", "visor"),
        "autodesk": ("autocad", "robot", "dxf", "dwg", "autodesk", "rtd"),
    }
    selected = [agent for agent, words in groups.items() if any(word in tokens for word in words)]
    return selected or ["backend", "uiux"]
