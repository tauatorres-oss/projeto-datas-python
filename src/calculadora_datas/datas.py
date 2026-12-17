from datetime import date, datetime


def parse_data(data_str: str, formato: str = "%d/%m/%Y") -> date:
    """Converte uma string no formato DD/MM/AAAA para um objeto date."""
    return datetime.strptime(data_str.strip(), formato).date()


def calcular_idade(
    data_nascimento: date,
    data_referencia: date | None = None,
) -> int:
    """
    Calcula a idade completa em anos de uma pessoa a partir da data de nascimento.

    Levanta ValueError se data_nascimento for posterior à data de referência.
    """
    hoje = data_referencia if data_referencia is not None else date.today()

    if data_nascimento > hoje:
        raise ValueError(
            "A data de nascimento não pode ser posterior à data de referência."
        )

    idade = hoje.year - data_nascimento.year
    if (hoje.month, hoje.day) < (data_nascimento.month, data_nascimento.day):
        idade -= 1

    return idade


def dias_para_data_futura(
    data_futura: date,
    data_referencia: date | None = None,
) -> int:
    """
    Calcula quantos dias inteiros faltam até uma data no futuro.

    Levanta ValueError se data_futura não for estritamente maior que data_referencia.
    """
    hoje = data_referencia if data_referencia is not None else date.today()

    if data_futura <= hoje:
        raise ValueError(
            "A data informada deve ser posterior à data de referência."
        )

    return (data_futura - hoje).days


def dias_desde_data_passada(
    data_passada: date,
    data_referencia: date | None = None,
) -> int:
    """
    Calcula quantos dias inteiros se passaram desde uma data no passado.

    Levanta ValueError se data_passada não for estritamente anterior a data_referencia.
    """
    hoje = data_referencia if data_referencia is not None else date.today()

    if data_passada >= hoje:
        raise ValueError(
            "A data informada deve ser anterior à data de referência (no passado)."
        )

    return (hoje - data_passada).days
