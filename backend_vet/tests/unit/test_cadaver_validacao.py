from app.routes.cadaver import validar_campos_obrigatorios


def test_todos_os_campos_obrigatorios_preenchidos():
    dados = {
        "especie": "Canina",
        "data_entrada": "2026-12-03",
        "status": "Congelado"
    }

    resultado = validar_campos_obrigatorios(dados)

    assert resultado == []


def test_identifica_especie_ausente():
    dados = {
        "data_entrada": "2026-12-03",
        "status": "Congelado"
    }

    resultado = validar_campos_obrigatorios(dados)

    assert resultado == ["especie"]


def test_identifica_data_entrada_ausente():
    dados = {
        "especie": "Canina",
        "status": "Congelado"
    }

    resultado = validar_campos_obrigatorios(dados)

    assert resultado == ["data_entrada"]


def test_identifica_status_ausente():
    dados = {
        "especie": "Canina",
        "data_entrada": "2026-12-03"
    }

    resultado = validar_campos_obrigatorios(dados)

    assert resultado == ["status"]


def test_identifica_todos_os_campos_ausentes():
    dados = {}

    resultado = validar_campos_obrigatorios(dados)

    assert resultado == ["especie", "data_entrada", "status"]