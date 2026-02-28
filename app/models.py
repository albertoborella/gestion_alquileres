from pydantic import field_validator
import reflex as rx
from sqlmodel import Field, Relationship
from datetime import date, datetime, timezone
from enum import Enum
from typing import Optional, List

# --- ENUMS ---
class EstadoContrato(str, Enum):
    ACTIVO = "activo"
    FINALIZADO = "finalizado"
    REVOCADO = "revocado"

class MetodoPago(str, Enum):
    EFECTIVO = "efectivo"
    TRANSFERENCIA = "transferencia"
    CHEQUE = "cheque"

# --- MODELOS ---
class Inquilino(rx.Model, table=True):
    """Personas o Empresas que alquilan"""
    razon_social: str = Field(index=True)
    domicilio: str
    celular: str | None = None
    condicion_iva: str | None = None
    cuit: str | None = None
    contratos: List["Contrato"] = Relationship(back_populates="inquilino")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class BienAlquilado(rx.Model, table=True):
    """La propiedad física"""
    direccion: str = Field(index=True)
    descripcion: str | None = None
    observaciones: str | None = None
    contratos: List["Contrato"] = Relationship(back_populates="bien")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class Contrato(rx.Model, table=True):
    """Une Inquilino + Bien por periodo"""
    fecha_inicio: date
    fecha_fin: date
    estado: EstadoContrato = Field(default=EstadoContrato.ACTIVO)
    inquilino_id: int = Field(foreign_key="inquilino.id")
    bien_id: int = Field(foreign_key="bienalquilado.id")
    inquilino: "Inquilino" = Relationship(back_populates="contratos")
    bien: "BienAlquilado" = Relationship(back_populates="contratos")
    pagos: List["PagoMensual"] = Relationship(back_populates="contrato")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator('fecha_fin')
    @classmethod
    def fecha_fin_posterior(cls, v, info):
        if 'fecha_inicio' in info.data and v <= info.data['fecha_inicio']:
            raise ValueError('fecha_fin debe ser posterior a fecha_inicio')
        return v
    

class PagoMensual(rx.Model, table=True):
    """Registro de pago mensual"""
    mes_periodo: date
    fecha_cobro: date 
    monto_total: float = Field(default=0.0)
    metodo_pago: MetodoPago = Field(default=MetodoPago.EFECTIVO)
    comprobante_nro: str | None = None
    observaciones: str | None = None
    contrato_id: int = Field(foreign_key="contrato.id")
    contrato: "Contrato" = Relationship(back_populates="pagos")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))