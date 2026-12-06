# 1-fáceis
Segue abaixo uma breve descrição de cada exercício feito nessa pasta:  

## 01 - Calculadora de média e situação do aluno  
### Objetivo  
Ler as notas de um aluno, calcular a média e informar se ele está aprovado, em recuperação ou reprovado, considerando também a frequência.  

### Conceitos
* `input()`
* casting (`float`, `ìnt`)
* `if/elif/else`
* `while`
* operadores lógicos (`and`, `or`)
* contadores e acumuladores

### Regras de negócio  
* Média >= 7 e frequência >= 75% -> **Aprovado**
* Média entre 4 e 6.9 e frequência > 75% -> **Recuperação**
* Qualquer outro caso (média < 4 **ou** frequência < 75%) -> **Reprovado**

### Funcionalidades  
* [ ] Perguntar quantas notas serão digitadas
* [ ] Validar cada nota (entre 0 a 10), repetindo a pergunta se for inválida
* [ ] Calcular a média usando um acumulador
* [ ] Pedir a frequência e validar (0 a 100)
* [ ] Mostrar a situação final
* [ ] Perguntar se o usuário quer calcular outro aluno

### Desafios extras  
* [ ] Tratar entrada não numérica com `try/except`
* [ ] Guardar todos os alunos numa lista de dicionários e mostrar um resumo da turma no final
* [ ] Calcular média ponderada (pesos diferentes por prova)

## 02 - Adivinhe o número
### Objetivo  
O computador sorteia um número e o jogador tenta acertar, recebendo dicas de "maior" ou "menor".  

### Conceitos
* `random.randint`
* `while`
* `break`
* Contadores
* `if/elif/else`

### Funcionalidades  
* [ ] Sortear um número entre 1 e 100
* [ ] Limitar o número de tentavias (ex.: 7)
* [ ] Dar dicas após cada palpite
* [ ] mostrar quantas tentativas o jogador usou
* [ ] Perguntar se o usuário quer jogar de novo

### Desafios extras  
* [ ] Níveis de dificuldade (fácil: 1-50, Médio: 1-100, Difícil: 1-200)
* [ ] Ranking das melhores partidas (menor número de tentativas) numa lista
* [ ] Inverter o jogo: Você pensa num número e o computador tenta adivinhar (busca binária)

## 02 - Sistema de radar
### Objetivo  
Simular um radar durante o dia a dia usando expressões lógicas.

### Conceitos
* `and`
* `or`
* `not`
* Precedência de operadores
* Funções com `return` booleano
* Uso de parênteses

### Funcionalidades  
* [ ] **Faixa BRT**: Libera se o veículo for ônibus **ou** (carro **e** 3+ pessoas **e** não for horário de pico)
* [ ] **Alerta de limite de velocidade**: Aceita se o veículo for de emergência, **ou** (velocidade <= 50 **e** distância < 50m)
* [ ] **Aquaplanagem**: Alerta se velocidade acima do limite **e** estiver chovendo
* [ ] Menu para escolher qual validação testar
* [ ] Modo de testes automáticos com vários cenários

### Desafios extras  
* [ ] Adicionar uma regra nova (ex.: Faixa BRT livre para idosos ou PCD)
* [ ] Mostrar no terminal a "tabela-verdade" de uma expressão qualquer
