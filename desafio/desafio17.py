# PASSO 1: ENTRADA DE DADOS (O que o usuário vai digitar)


# Aqui vai usar a função print(), 
print("Digite os horários (0 a 23 para horas, 0 a 59 para minutos)")

# Aqui vai usar:
# - variável, para guardar a hora inicial
# - input(), para o usuário digitar
# - int(), para transformar o valor digitado em número inteiro
h_inicio = int(input("Hora que começou: "))


m_inicio = int(input("Minuto que começou: "))


h_fim = int(input("Hora que terminou: "))


m_fim = int(input("Minuto que terminou: "))


#para guardar o preço por minuto
#float(), porque o preço pode ter casas decimais
preco_minuto = float(input("Preço do minuto normal (R$): "))


# =================================================================
# PASSO 2: CONVERSÃO PARA MINUTOS TOTAIS (A mágica da linha do tempo)




# Essa conta transforma hora e minuto em minutos totais.
tempo_inicio = (h_inicio * 60) + m_inicio


# - operação matemática
# Faz a mesma conversão para o horário final.
tempo_fim = (h_fim * 60) + m_fim


# =================================================================
# PASSO 3: O TRUQUE DA MADRUGADA (Virada de dia)
# =================================================================

# Verificamos se o horário final ficou "menor" que o horário inicial.
# Se isso aconteceu, significa que a ligação atravessou a meia-noite.
# Exemplo: começou às 23:00 e terminou às 01:00.
# Como 01:00 em minutos é menor que 23:00, somamos 1440 minutos
# (que equivalem a 24 horas) ao horário final para representar o dia seguinte.
if tempo_fim < tempo_inicio:
    tempo_fim = tempo_fim + 1440

# Criamos uma variável para funcionar como um "cofrinho".
# Ela começa com 0 e vai acumulando o valor de cada minuto da ligação,
# já considerando o desconto correto de cada faixa de horário.
total_com_desconto = 0.0

# Calculamos a duração total da ligação em minutos.
# Isso é feito subtraindo o minuto inicial do minuto final.
minutos_totais = tempo_fim - tempo_inicio


# =================================================================
# PASSO 4: O LOOP (Analisando minuto por minuto da ligação)
# =================================================================

# Esse laço percorre todos os minutos da ligação, um por um.
# A variável "agora" funciona como um relógio em minutos.
# Ela começa em "tempo_inicio" e vai até um minuto antes de "tempo_fim".
#
# Exemplo:
# Se a ligação começou às 10:00 e terminou às 10:03,
# o laço vai passar pelos minutos 10:00, 10:01 e 10:02.
# Isso acontece porque range(início, fim) inclui o início,
# mas não inclui o valor final.
for agora in range(tempo_inicio, tempo_fim):
    
    # O operador % (módulo) pega o resto da divisão.
    # Aqui ele é usado para fazer o relógio "voltar para o começo do dia"
    # caso a contagem passe de 1440 minutos.
    #
    # Como um dia tem 1440 minutos:
    # - 0 representa 00:00
    # - 60 representa 01:00
    # - 1439 representa 23:59
    #
    # Se "agora" passar disso por causa da virada de madrugada,
    # o % 1440 transforma o valor novamente em um horário válido do dia.
    minuto_do_dia = agora % 1440
    
    # Agora o programa descobre em qual faixa de horário esse minuto está.
    # Cada faixa tem um desconto diferente.
    
    # Faixa 1: das 00:00 até 09:00
    # Nessa faixa, o minuto tem 50% de desconto.
    if 0 <= minuto_do_dia <= 540:
        desconto = 0.50
        
    # Faixa 2: das 09:01 até 18:00
    # Nessa faixa, não há desconto.
    elif 541 <= minuto_do_dia <= 1080:
        desconto = 0.00
        
    # Faixa 3: das 18:01 até 21:00
    # Nessa faixa, o minuto tem 30% de desconto.
    elif 1081 <= minuto_do_dia <= 1260:
        desconto = 0.30
        
    # Faixa 4: das 21:01 até 23:59
    # Se o minuto não caiu em nenhuma das faixas anteriores,
    # então ele pertence a essa última faixa, com 40% de desconto.
    else:
        desconto = 0.40

    # Calculamos o valor de apenas 1 minuto da ligação,
    # aplicando o desconto correspondente ao horário.
    #
    # Exemplo:
    # se o preço normal for 1.00 e o desconto for 50%,
    # então o valor pago nesse minuto será:
    # 1.00 * (1 - 0.50) = 0.50
    valor_descontado = preco_minuto * (1 - desconto)
    
    # Somamos o valor desse minuto ao total acumulado.
    # Como isso acontece a cada repetição do laço,
    # no final teremos o preço total da ligação com todos os descontos aplicados.
    total_com_desconto = total_com_desconto + valor_descontado


# =================================================================
# PASSO 5: RESULTADOS FINAIS (A nota fiscal)
# =================================================================

# Calculamos quanto a ligação custaria sem nenhum desconto.
# Basta multiplicar a quantidade total de minutos pelo preço normal por minuto.
valor_cheio = minutos_totais * preco_minuto

# Mostramos um título para organizar a saída final.
print("\n--- RESULTADO ---")

# Exibimos a duração total da ligação em minutos.
print(f"Tempo de conversa: {minutos_totais} minutos")

# Exibimos o valor sem desconto.
# O :.2f serve para mostrar sempre 2 casas decimais, como em valores monetários.
print(f"Preço sem desconto: R$ {valor_cheio:.2f}")

# Exibimos o valor final com os descontos aplicados minuto por minuto.
print(f"Preço final a pagar: R$ {total_com_desconto:.2f}")