"""
🔴 ADAPTADOR DE ENTRADA - Router de FastAPI para Cuentas Bancarias
Traduce las peticiones HTTP a llamadas al servicio de aplicación.
Aquí se hace la inyección de dependencias y el mapeo de excepciones de dominio a HTTP.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.application.user_service import CuentaService
from app.domain.exceptions import (
    CuentaNoEncontradaError,
    CuentaDuplicadaError,
    ErrorOperacionCuentaError,
)
from app.infrastructure.adapters.postgres_user_repository import (
    MySQLCuentaRepository,
    get_db,
)
from app.infrastructure.adapters.rabbitmq_message_broker import RabbitMQMessageBroker

router = APIRouter()


def get_cuenta_service(db: Session = Depends(get_db)) -> CuentaService:
    """Inyección de dependencias: crea el servicio con sus adaptadores concretos."""
    repository = MySQLCuentaRepository(db)
    message_broker = RabbitMQMessageBroker()
    return CuentaService(repository=repository, message_broker=message_broker)


# ───── ENDPOINTS ─────

@router.get("/")
async def raiz():
    return {"mensaje": "API Bancaria Funcionando. Ve a /docs para ver los endpoints."}


@router.get("/cuentas/")
async def listar_cuentas(service: CuentaService = Depends(get_cuenta_service)):
    """Listar todas las cuentas bancarias."""
    cuentas = service.listar_cuentas()
    return [
        {"id": c.id, "titular": c.titular, "tipo": c.tipo, "saldo": c.saldo}
        for c in cuentas
    ]


@router.get("/cuentas/{cuenta_id}")
async def obtener_cuenta(
    cuenta_id: int,
    service: CuentaService = Depends(get_cuenta_service),
):
    """Obtener una cuenta bancaria por su ID."""
    try:
        cuenta = service.obtener_cuenta(cuenta_id)
        return {"id": cuenta.id, "titular": cuenta.titular, "tipo": cuenta.tipo, "saldo": cuenta.saldo}
    except CuentaNoEncontradaError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/cuentas/")
async def crear_cuenta(
    titular: str,
    tipo: str,
    saldo: float,
    service: CuentaService = Depends(get_cuenta_service),
):
    """Crear una nueva cuenta bancaria. Genera un resumen de apertura y lo envía por RabbitMQ."""
    try:
        resultado = await service.crear_cuenta(titular, tipo, saldo)
        return resultado
    except CuentaDuplicadaError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/cuentas/{cuenta_id}")
async def eliminar_cuenta(
    cuenta_id: int,
    service: CuentaService = Depends(get_cuenta_service),
):
    """Cerrar/eliminar una cuenta bancaria."""
    try:
        resultado = await service.eliminar_cuenta(cuenta_id)
        return resultado
    except CuentaNoEncontradaError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ErrorOperacionCuentaError as e:
        raise HTTPException(status_code=500, detail=str(e))
