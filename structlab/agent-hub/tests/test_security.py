from app.github_context import is_allowed_repository_path


def test_allows_structlab_source_and_docs():
    assert is_allowed_repository_path("structlab/app/main.py")
    assert is_allowed_repository_path("structlab/README.md")
    assert is_allowed_repository_path("structlab/calculadoras.html")


def test_rejects_env_files_and_dependencies():
    assert not is_allowed_repository_path("structlab/.env")
    assert not is_allowed_repository_path("structlab/.env.example")
    assert not is_allowed_repository_path("structlab/.venv/lib/site.py")
    assert not is_allowed_repository_path("structlab/node_modules/pkg/index.js")


def test_rejects_files_outside_structlab_and_binary_files():
    assert not is_allowed_repository_path(".github/workflows/ci.yml")
    assert not is_allowed_repository_path("structlab/model.ifc")
    assert not is_allowed_repository_path("structlab/image.png")
