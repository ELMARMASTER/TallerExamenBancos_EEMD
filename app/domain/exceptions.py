class CuentaNoEncontradaError(Exception):
  
    def __init__(self, cuenta_id: int):
        self.cuenta_id = cuenta_id
        super().__init__(f"No se encontró la cuenta con ID {cuenta_id}")


class CuentaDuplicadaError(Exception):

    def __init__(self, titular: str):
        self.titular = titular
        super().__init__(f"Error al crear la cuenta para el titular '{titular}'")


class ErrorOperacionCuentaError(Exception):

    def __init__(self, cuenta_id: int, detalle: str):
        self.cuenta_id = cuenta_id
        super().__init__(f"Error en operación de cuenta {cuenta_id}: {detalle}")
