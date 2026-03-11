"""
🔵 CAPA DE DOMINIO - Modelos
Entidades puras del negocio bancario. No dependen de ningún framework ni librería externa.
"""
from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class CuentaBancaria:
    """Entidad de dominio que representa una cuenta bancaria."""
    titular: str
    tipo: str        # Ejemplo: "Ahorro", "Corriente"
    saldo: float
    id: Optional[int] = field(default=None)

    def generar_resumen_apertura(self) -> str:
        """Genera un resumen de apertura de la cuenta."""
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
