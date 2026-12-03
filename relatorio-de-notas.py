alunos = [
    {"nome": "João", "notas": [8.0, 9.5, 6.7]},
    {"nome": "Maria", "notas": [9.1, 5.6, 8.9]}
]


def calcular_media(notas):
    """
    Essa função recebe uma lista de notas.
    Essa lista específica é o valor da chave "notas"
    no dicionário alunos.

    Seu retorno usa uma função nativa que soma os valores
    da lista de notas e, após isso, divide por outra função
    que retorna o tamanho da lista de notas.
    """
    return sum(notas) / len(notas)


def verificar_aprovacao(media, media_minima=7.0):
    """
    Verifica a aprovação do aluno a partir da média obtida
    pelo aluno, resultado da função calcular_media().

    Define o status do aluno através da comparação com a
    média de corte representada por media_minima.
    """
    if media >= media_minima:
        return "aprovado"
    else:
        return "reprovado"


def gerar_relatorio(alunos):
    """
    Irá criar um relatório de cada aluno com as devidas
    informações de nome, média e status de aprovação.

    Por meio do for, percorre cada aluno na lista alunos,
    onde a média é o valor obtido na função calcular_media()
    dentro da lista de notas.

    Também obtém o status através da função
    verificar_aprovacao().
    """
    print("RELATÓRIO DE DESEMPENHO DOS ALUNOS:")

    for aluno in alunos:
        media = calcular_media(aluno["notas"])
        status = verificar_aprovacao(media, media_minima=7.0)

        print(f"Nome: {aluno['nome']}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {status}")
        print("=" * 30)


gerar_relatorio(alunos) 