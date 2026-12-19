from app.main import app


def test_swagger_documents_admin_token_authorization():
    schema = app.openapi()
    security_schemes = schema["components"]["securitySchemes"]

    assert "StructLabAdminToken" in security_schemes
    assert security_schemes["StructLabAdminToken"] == {
        "type": "apiKey",
        "in": "header",
        "name": "X-StructLab-Token",
        "description": (
            "Ingresá el valor de STRUCTLAB_ADMIN_TOKEN configurado en Render."
        ),
    }

    agents_operation = schema["paths"]["/agents"]["get"]
    assert {"StructLabAdminToken": []} in agents_operation["security"]
