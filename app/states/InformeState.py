import reflex as rx
from sqlmodel import select, and_
from typing import List, Dict, Any
from app.models import PagoMensual, Contrato, Inquilino, BienAlquilado
from datetime import datetime, date
import calendar # Asegúrate de que esta sea la única referencia a 'calendar'

class InformeState(rx.State):
    pagos_informe: List[Dict[str, Any]] = []
    total_recaudado: float = 0.0
    mes_filtro: str = datetime.now().strftime("%Y-%m") 

    @rx.event
    def set_mes_filtro(self, valor: str):
        self.mes_filtro = valor

    @rx.event
    def generar_informe_financiero(self):
        """Busca ingresos reales por fecha_cobro con Joins explícitos."""
        try:
            with rx.session() as session:
                anio, mes = map(int, self.mes_filtro.split("-"))
                primer_dia = date(anio, mes, 1)
                ultimo_dia = date(anio, mes, calendar.monthrange(anio, mes)[1])

                statement = (
                    select(PagoMensual, Contrato, Inquilino, BienAlquilado)
                    .join(Contrato, PagoMensual.contrato_id == Contrato.id) 
                    .join(Inquilino, Contrato.inquilino_id == Inquilino.id) 
                    .join(BienAlquilado, Contrato.bien_id == BienAlquilado.id) 
                    .where(
                        and_(
                            PagoMensual.fecha_cobro >= primer_dia,
                            PagoMensual.fecha_cobro <= ultimo_dia
                        )
                    )
                    .order_by(PagoMensual.fecha_cobro.desc())
                )
                
                results = session.exec(statement).all()
                self.total_recaudado = sum(p.monto_total for p, c, i, b in results)
                self.pagos_informe = [
                    {
                        "inquilino": i.razon_social,
                        "bien": b.direccion,
                        "monto": f"$ {p.monto_total:,.2f}",
                        "fecha_real": p.fecha_cobro.strftime("%d/%m/%Y"),
                        "concepto": p.mes_periodo.strftime("%m/%Y"),
                        "metodo": p.metodo_pago.value if hasattr(p.metodo_pago, 'value') else str(p.metodo_pago)
                    }
                    for p, c, i, b in results
                ]
                
        except Exception as e:
            print(f"Error detallado: {e}")
            return rx.window_alert(f"Error al generar informe: {str(e)}")


