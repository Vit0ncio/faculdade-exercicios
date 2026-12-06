def pode_usar_faixa(veiculo, qtd_pessoas, hor_pico):
    return veiculo == "onibus" or (veiculo == "carro" and qtd_pessoas >= 3 and not hor_pico)

def limite_velocidade(emergencia, velocidade, distancia):
    return emergencia or (velocidade <= 50 and distancia < 50)

def aquaplanagem(velocidade, chovendo):
    return velocidade > 50 and chovendo
