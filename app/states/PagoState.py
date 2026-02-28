import reflex as rx
from sqlmodel import select, col
from typing import List, Any, Dict
from app.models import PagoMensual, Contrato, Inquilino
from datetime import datetime

class PagoState(rx.State):
    pagos_contrato: List[Dict[str, Any]] = []
    total_pagos: int = 0
    is_open: bool = False
    ver_tabla_historial: bool = False
    nombre_inquilino_pago: str = ""
    contrato_id_actual: int = 0
    form_data: Dict[str, Any] = {}

    @rx.event
    def set_is_open(self, value: bool):
        self.is_open = value

    @rx.event
    def preparar_cobro(self, contrato: Dict[str, Any]):
        """Abre el modal para registrar un nuevo pago."""
        self.contrato_id_actual = int(contrato["id"])
        self.nombre_inquilino_pago = f"{contrato['razon_social']} ({contrato['bien_direccion']})"
        self.ver_tabla_historial = False
        self.is_open = True
        # Cargamos el historial de fondo para que ya esté listo al cerrar el modal
        yield PagoState.load_pagos_por_contrato

    @rx.event
    def ver_historial(self, contrato: Dict[str, Any]):
        """Muestra/Oculta la tabla de historial (Toggle)."""
        nuevo_id = int(contrato["id"])
        
        if self.contrato_id_actual == nuevo_id and self.ver_tabla_historial:
            self.ver_tabla_historial = False
            return 
        
        self.contrato_id_actual = nuevo_id
        self.nombre_inquilino_pago = f"{contrato['razon_social']} - {contrato['bien_direccion']}"
        self.ver_tabla_historial = True 
        yield PagoState.load_pagos_por_contrato
        yield rx.scroll_to("detalle-pagos-seccion")

    @rx.event
    def cerrar_detalle(self):
        """Aseguramos que esta función limpie el ID para ocultar la tabla"""
        self.contrato_id_actual = 0
        self.pagos_contrato = []

    @rx.event
    def cerrar_detalle(self):
        self.ver_tabla_historial = False
        """Oculta la tabla de pagos inferiores."""
        self.contrato_id_actual = 0
        self.pagos_contrato = []

    @rx.event
    def guardar_pago(self, data: Dict[str, Any]):
        try:
            with rx.session() as session:
                nuevo_pago = PagoMensual(
                    contrato_id=self.contrato_id_actual,
                    monto_total=float(data["monto_total"]),
                    mes_periodo=datetime.strptime(data["mes_periodo"] + "-01", "%Y-%m-%d").date(),
                    fecha_cobro=datetime.strptime(data["fecha_cobro"], "%Y-%m-%d").date(),
                    metodo_pago=data["metodo_pago"],
                    comprobante_nro=data.get("comprobante_nro"),
                    observaciones=data.get("observaciones")
                )
                session.add(nuevo_pago)
                session.commit()
            
            self.is_open = False # Cerramos el modal
            self.ver_tabla_historial = True 
            yield PagoState.load_pagos_por_contrato # Refrescamos la tabla de detalle
            yield rx.scroll_to("detalle-pagos-seccion")
            return rx.toast.success(f"Pago de {self.nombre_inquilino_pago} registrado.")
        except Exception as e:
            return rx.window_alert(f"Error: {str(e)}")

    @rx.event
    def load_pagos_por_contrato(self):
        with rx.session() as session:
            statement = select(PagoMensual).where(PagoMensual.contrato_id == self.contrato_id_actual).order_by(PagoMensual.fecha_cobro.desc())
            results = session.exec(statement).all()

            self.total_pagos = len(results)
            
            self.pagos_contrato = [
                {
                    "periodo": p.mes_periodo.strftime("%m/%Y"),
                    "monto": f"$ {p.monto_total:,.2f}",
                    "fecha": p.fecha_cobro.strftime("%d/%m/%Y"),
                    "metodo": p.metodo_pago.value if hasattr(p.metodo_pago, 'value') else str(p.metodo_pago)
                } for p in results
            ]



