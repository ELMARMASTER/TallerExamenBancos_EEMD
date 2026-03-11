from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class CuentaBancaria:

    titular: str
    tipo: str
    saldo: float
    id: Optional[int] = field(default=None)

    def generar_resumen_apertura(self) -> str:

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return (
            f"═══════════════════════════════════════\n"
            f"   RESUMEN DE APERTURA DE CUENTA\n"
            f"═══════════════════════════════════════\n"
            f"  ID Cuenta:  {self.id}\n"
            f"  Titular:    {self.titular}\n"
            f"  Tipo:       {self.tipo}\n"
            f"  Saldo:      ${self.saldo:,.2f}\n"
            f"  Fecha:      {fecha}\n"
            f"═══════════════════════════════════════"
        )
