from app.agents import route_by_keywords

def test_routes_structural_calculation():
    assert route_by_keywords("Implementar cálculo de torsión") == ["engineering"]

def test_routes_autodesk_and_geometry():
    assert route_by_keywords("Importar DXF de AutoCAD y visualizar sección 3D") == ["autodesk", "geometry"]

def test_general_task_has_default_team():
    assert route_by_keywords("Mejorar el proyecto") == ["backend", "uiux"]
