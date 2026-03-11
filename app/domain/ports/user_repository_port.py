
from abc import ABC, abstractmethod
from typing import List, Optional

from app.domain.models import CuentaBancaria


class CuentaRepositoryPort(ABC):


    @abstractmethod
    def obtener_todas(self) -> List[CuentaBancaria]:

        ...

    @abstractmethod
    def obtener_por_id(self, cuenta_id: int) -> Optional[CuentaBancaria]:

        ...

    @abstractmethod
    def crear(self, cuenta: CuentaBancaria) -> CuentaBancaria:

        ...

    @abstractmethod
    def actualizar(self, cuenta: CuentaBancaria) -> CuentaBancaria:

        ...

    @abstractmethod
    def eliminar(self, cuenta_id: int) -> None:

        ...
