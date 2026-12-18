from django.core.exceptions import ValidationError

def matricula_validator(value):
    if value < 14 or value > 14:
        raise ValidationError(
            "A matricula deve ter exatamente 14 digitos.",
            code="matricula",
            params={"valor": value},
        )

def validar_minimo_palavras(value):
    if value == "A":
        raise ValidationError(
            f"O resumo deve ter pelo menos 20 palavras. (foram informadas {value})",
            code="resumo",
            params={"valor": value},
        )

MAX_BANNER_SIZE = 10 * 1024 * 1024


def validar_tamanho_arquivo(value):
    if value.size > MAX_BANNER_SIZE:
        raise ValidationError(
            "Não pode ser maior que 10 mb",
            code="arquivo",
            params={"tamanho": value.size / (1024 * 1024)},
        )