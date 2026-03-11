"""
🔴 ADAPTADOR DE SALIDA - Repositorio MySQL para Cuentas Bancarias
Implementación concreta del puerto CuentaRepositoryPort usando SQLAlchemy + MySQL.
"""
from typing import List, Optional

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

from app.domain.models import CuentaBancaria
from app.domain.ports.user_repository_port import CuentaRepositoryPort
from app.infrastructure.config import DATABASE_URL

# --- SQLAlchemy setup ---
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class CuentaORM(Base):
    """Modelo ORM de SQLAlchemy (pertenece a infraestructura, NO al dominio)."""
    __tablename__ = "cuentas_bancarias"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    titular = Column(String(255), nullable=False)
    tipo = Column(String(100), nullable=False)       # Ej: "Ahorro", "Corriente"
    saldo = Column(Float, nullable=False, default=0.0)


# Crear las tablas al importar
Base.metadata.create_all(bind=engine)


def get_db() -> Session:
    """Generador de sesión de base de datos para inyección de dependencias."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class MySQLCuentaRepository(CuentaRepositoryPort):
    """Adaptador que implementa el puerto de repositorio usando MySQL."""

    def __init__(self, db: Session):
        self._db = db

    # --- Mappers: ORM <-> Dominio ---
    @staticmethod
    def _to_domain(orm_obj: CuentaORM) -> CuentaBancaria:
        """Convierte un objeto ORM a una entidad de dominio."""
        return CuentaBancaria(
            id=orm_obj.id,
            titular=orm_obj.titular,
            tipo=orm_obj.tipo,
            saldo=orm_obj.saldo,
        )

    # --- Implementación del puerto ---

    def obtener_todas(self) -> List[CuentaBancaria]:
        orm_list = self._db.query(CuentaORM).all()
        return [self._to_domain(c) for c in orm_list]

    def obtener_por_id(self, cuenta_id: int) -> Optional[CuentaBancaria]:
        orm_obj = self._db.query(CuentaORM).filter(CuentaORM.id == cuenta_id).first()
        if orm_obj is None:
            return None
        return self._to_domain(orm_obj)

    def crear(self, cuenta: CuentaBancaria) -> CuentaBancaria:
        orm_obj = CuentaORM(
            titular=cuenta.titular,
            tipo=cuenta.tipo,
            saldo=cuenta.saldo,
        )
        self._db.add(orm_obj)
        self._db.commit()
        self._db.refresh(orm_obj)
        return self._to_domain(orm_obj)

    def actualizar(self, cuenta: CuentaBancaria) -> CuentaBancaria:
        orm_obj = self._db.query(CuentaORM).filter(CuentaORM.id == cuenta.id).first()
        if orm_obj:
            orm_obj.titular = cuenta.titular
            orm_obj.tipo = cuenta.tipo
            orm_obj.saldo = cuenta.saldo
            self._db.commit()
            self._db.refresh(orm_obj)
        return self._to_domain(orm_obj)

    def eliminar(self, cuenta_id: int) -> None:
        orm_obj = self._db.query(CuentaORM).filter(CuentaORM.id == cuenta_id).first()
        if orm_obj:
            self._db.delete(orm_obj)
            self._db.commit()
