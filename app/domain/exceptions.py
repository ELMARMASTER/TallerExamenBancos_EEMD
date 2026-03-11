"""
🔵 CAPA DE DOMINIO - Excepciones
Excepciones propias del dominio bancario. No usan HTTPException ni nada de infraestructura.
"""


class CuentaNoEncontradaError(Exception):
    """Se lanza cuando no se encuentra una cuenta bancaria por su ID."""
    def __init__(self, cuenta_id: int):
        self.cuenta_id = cuenta_id
        super().__init__(f"No se encontró la cuenta con ID {cuenta_id}")


class CuentaDuplicadaError(Exception):
    """Se lanza cuando ocurre un conflicto al crear una cuenta."""
    def __init__(self, titular: str):
        self.titular = titular
        super().__init__(f"Error al crear la cuenta para el titular '{titular}'")


class ErrorOperacionCuentaError(Exception):
    """Se lanza cuando ocurre un error genérico en una operación de cuenta."""
    def __init__(self, cuenta_id: int, detalle: str):
        self.cuenta_id = cuenta_id
        super().__init__(f"Error en operación de cuenta {cuenta_id}: {detalle}")
