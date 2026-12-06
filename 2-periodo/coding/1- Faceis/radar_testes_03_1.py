import radar_03 as radar

assert radar.pode_usar_faixa("onibus", 30, True) is True
assert radar.pode_usar_faixa("carro", 4, False) is True
assert radar.pode_usar_faixa("carro", 4, True) is False
assert radar.pode_usar_faixa("carro", 2, False) is False

assert radar.limite_velocidade(True, 100, 32) is True
assert radar.limite_velocidade(False, 100, 32) is False
assert radar.limite_velocidade(False, 35, 20) is True
assert radar.limite_velocidade(False, 35, 150) is False

assert radar.aquaplanagem(65, True) is True
assert radar.aquaplanagem(35, True) is False
assert radar.aquaplanagem(65, False) is False
assert radar.aquaplanagem(35, False) is False

print("Todos os testes passaram!")
