"""Cobertura de destino Alfa informada pela operação do FreteWay."""

import re

from app.integrations.alfa.exceptions import AlfaNoQuoteError


# Faixas de CEP das UFs atendidas. GO e DF possuem faixas intercaladas.
DESTINATION_CEP_RANGES = (
    ("01000000", "19999999", "SP"),
    ("20000000", "28999999", "RJ"),
    ("29000000", "29999999", "ES"),
    ("30000000", "39999999", "MG"),
    ("70000000", "72799999", "DF"),
    ("72800000", "72999999", "GO"),
    ("73000000", "73699999", "DF"),
    ("73700000", "76799999", "GO"),
    ("78000000", "78899999", "MT"),
    ("79000000", "79999999", "MS"),
    ("80000000", "87999999", "PR"),
    ("88000000", "89999999", "SC"),
    ("90000000", "99999999", "RS"),
)


def validate_destination_coverage(zipcode: str) -> None:
    """Impede cotações fora das UFs atendidas, mesmo se a API retornar preço."""
    cep = re.sub(r"\D", "", zipcode)
    if len(cep) == 8 and any(start <= cep <= end for start, end, _ in DESTINATION_CEP_RANGES):
        return
    raise AlfaNoQuoteError(
        "Destino fora da cobertura da Alfa. UFs atendidas: "
        "SP, PR, SC, RS, MG, GO, DF, ES, RJ, MS e MT."
    )
