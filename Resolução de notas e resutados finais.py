# Solicita ao usuário a primeira nota (N1)
n1 = float(input("Digite a Nota 1 (N1): "))

# Solicita ao usuário a segunda nota (N2)
n2 = float(input("Digite a Nota 2 (N2): "))

# Solicita a frequência do aluno (em porcentagem)
# A média é a soma das duas notas dividida por 2
media = (n1 + n2) / 2

# Exibe a média calculada (com 2 casas decimais)
print(f"Média calculada: {media:.2f}")

# Verifica se o aluno está APROVADO
# Condição:
# - média maior ou igual a 7
# - frequência maior ou igual a 75
if media >= 7 and frequencia >= 75:
    print("Situação: APROVADO")

# Verifica se o aluno está em RECUPERAÇÃO
# Condição:
# - média entre 5 e 7 (não incluindo 7)
# - frequência maior ou igual a 75
elif media >= 5 and media < 7 and frequencia >= 75:
    print("Situação: RECUPERAÇÃO")

# Caso nenhuma das condições anteriores seja atendida,
# o aluno está REPROVADO
# Condição:
# - média menor que 5 OU frequência menor que 75
else:
    print("Situação: REPROVADO")