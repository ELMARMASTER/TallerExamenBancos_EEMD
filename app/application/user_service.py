from typing import List

from app.domain.models import CuentaBancaria
from app.domain.exceptions import (
    CuentaNoEncontradaError,
    CuentaDuplicadaError,
    ErrorOperacionCuentaError,
)
from app.domain.ports.user_repository_port import CuentaRepositoryPort
from app.domain.ports.message_broker_port import MessageBrokerPort


class CuentaService:

    def __init__(
        self,
        repository: CuentaRepositoryPort,
        message_broker: MessageBrokerPort,
    ):
        self._repository = repository
        self._message_broker = message_broker

    def listar_cuentas(self) -> List[CuentaBancaria]:
        """Caso de uso: listar todas las cuentas bancarias."""
        return self._repository.obtener_todas()

    def obtener_cuenta(self, cuenta_id: int) -> CuentaBancaria:
        """Caso de uso: obtener una cuenta por ID."""
        cuenta = self._repository.obtener_por_id(cuenta_id)
        if cuenta is None:
            raise CuentaNoEncontradaError(cuenta_id)
        return cuenta

    async def crear_cuenta(self, titular: str, tipo: str, saldo: float) -> dict:
        """
        Caso de uso: crear una nueva cuenta bancaria.
        Al crearla, genera un resumen de apertura y lo envía por RabbitMQ.
        """
        nueva_cuenta = CuentaBancaria(titular=titular, tipo=tipo, saldo=saldo)
        try:
            cuenta_creada = self._repository.crear(nueva_cuenta)
        except Exception:
            raise CuentaDuplicadaError(titular)

        # Generar el resumen de apertura y enviarlo por RabbitMQ
        resumen = cuenta_creada.generar_resumen_apertura()
        await self._message_broker.publicar_mensaje(resumen)

        return {
            "status": "Cuenta creada exitosamente",
            "cuenta": {
                "id": cuenta_creada.id,
                "titular": cuenta_creada.titular,
                "tipo": cuenta_creada.tipo,
                "saldo": cuenta_creada.saldo,
            },
            "resumen_apertura": resumen,
        }

    async def eliminar_cuenta(self, cuenta_id: int) -> dict:
        """Caso de uso: cerrar/eliminar una cuenta bancaria."""
        cuenta = self._repository.obtener_por_id(cuenta_id)
        if cuenta is None:
            raise CuentaNoEncontradaError(cuenta_id)

        titular = cuenta.titular
        try:
            self._repository.eliminar(cuenta_id)
        except Exception as e:
            raise ErrorOperacionCuentaError(cuenta_id, str(e))

        await self._message_broker.publicar_mensaje(
            f"CIERRE DE CUENTA: La cuenta {cuenta_id} del titular '{titular}' fue cerrada permanentemente."
        )
        return {
            "status": "Cuenta cerrada correctamente",
            "id": cuenta_id,
            "titular": titular,
        }
