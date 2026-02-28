from datetime import datetime
import reflex as rx
from app.states.PagoState import PagoState

def modal_registro_pago() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(f"Registrar Pago: {PagoState.nombre_inquilino_pago}"),
            rx.form(
                rx.vstack(
                    rx.text("Monto a Cobrar"),
                    rx.input(name="monto_total", placeholder="Ej: 150000", type="number"),
                    rx.text("Mes correspondiente"),
                    rx.input(name="mes_periodo", type="date"), 
                    rx.button("Confirmar Cobro", type="submit"),
                    spacing="3"
                ),
                on_submit=PagoState.guardar_pago 
            ),
            rx.dialog.close(rx.button("Cancelar", on_click=lambda: PagoState.set_is_open(False)))
        ),
        open=PagoState.is_open,
    )

def modal_cobro_contrato() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(f"Cobro: {PagoState.nombre_inquilino_pago}"),
            rx.form(
                rx.vstack(
                    rx.input(
                        name="contrato_id", 
                        value=PagoState.form_data["contrato_id"], 
                        type="hidden"
                    ),
                    
                    rx.text("Monto Total", size="2", weight="bold"),
                    rx.input(name="monto_total", type="number", placeholder="0.00"),

                    rx.hstack(
                        rx.vstack(
                            rx.text("Periodo (Mes/Año)", size="2"),
                            rx.input(name="mes_periodo", type="month", width="100%"),
                        ),
                        rx.vstack(
                            rx.text("Fecha Cobro", size="2"),
                            rx.input(
                                name="fecha_cobro", 
                                type="date", 
                                default_value=datetime.now().strftime("%Y-%m-%d"),
                                width="100%"
                            ),
                        ),
                        width="100%"
                    ),

                    rx.text("Método de Pago", size="2"),
                    rx.select(
                        ["EFECTIVO", "TRANSFERENCIA", "DEPOSITO"],
                        name="metodo_pago",
                        default_value="EFECTIVO"
                    ),
                    rx.hstack(
                        rx.dialog.close(rx.button("Cancelar", variant="soft", color_scheme="gray")),
                        rx.button("Guardar Pago", type="submit", color_scheme="green"),
                        padding_top="1em", justify="end", width="100%"
                    ),
                    spacing="3"
                ),
                on_submit=PagoState.guardar_pago
            ),
        ),
        open=PagoState.is_open,
        on_open_change=PagoState.set_is_open
    )
