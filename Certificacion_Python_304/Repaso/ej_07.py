def validar_edad(edad):
    if edad < 0 or edad > 120:
        raise ValueError("la edad deve de estar entre 0 y 120")
    return edad 
def test_limits_incluidos():
    assert validar_edad(0)==0
    assert validar_edad(120)==120
    print("Pruebas de limites incluidos correctas")
test_limits_incluidos()