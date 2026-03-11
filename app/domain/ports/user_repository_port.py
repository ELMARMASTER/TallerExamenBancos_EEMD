"""
🟡 PUERTO DE SALIDA - Repositorio de Cuentas Bancarias
Interfaz abstracta que define cómo el dominio interactúa con la persistencia.
La implementación concreta (PostgreSQL, MySQL, etc.) va en infraestructura.
"""
from abc import ABC, abstractmethod
from typing import List, Optional

from app.domain.models import CuentaBancaria


class CuentaRepositoryPort(ABC):
    """Puerto (interfaz) para la persistencia de cuentas bancarias."""

    @abstractmethod
    def obtener_todas(self) -> List[CuentaBancaria]:
        """Retorna todas las cuentas bancarias."""
        ...

    @abstractmethod
    def obtener_por_id(self, cuenta_id: int) -> Optional[CuentaBancaria]:
        """Retorna una cuenta por su ID, o None si no existe."""
        ...

    @abstractmethod
    def crear(self, cuenta: CuentaBancaria) -> CuentaBancaria:
        """Crea una nueva cuenta y retorna la entidad con su ID asignado."""
        ...

    @abstractmethod
    def actualizar(self, cuenta: CuentaBancaria) -> CuentaBancaria:
        """Actualiza los datos de una cuenta existente."""
        ...

    @abstractmethod
    def eliminar(self, cuenta_id: int) -> None:
        """Elimina una cuenta por su ID."""
        ...
