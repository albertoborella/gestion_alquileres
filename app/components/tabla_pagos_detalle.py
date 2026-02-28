import reflex as rx
from app.states.PagoState import PagoState

def tabla_pagos_detalle() -> rx.Component:
    return rx.cond(
        PagoState.ver_tabla_historial,
        rx.vstack(
            rx.hstack(
                rx.vstack(
                    rx.heading(f"Historial: {PagoState.nombre_inquilino_pago}", size="4", color="white"),
                    rx.badge(
                        f"Total de pagos registrados: {PagoState.total_pagos}", 
                        color_scheme="blue", 
                        variant="surface"
                    ),
                    id="detalle-pagos-seccion",
                    align_items="start",
                    spacing="1",
                    transition="all 0.5s ease-in-out",
                ),
                rx.spacer(),
                rx.button(rx.icon("x"), on_click=PagoState.cerrar_detalle, variant="ghost", color_scheme="gray"),
                width="100%", align="center", padding_bottom="1em"
            ),
            rx.box(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Periodo"),
                            rx.table.column_header_cell("Monto"),
                            rx.table.column_header_cell("Cobrado"),
                            rx.table.column_header_cell("Método"),
                        )
                    ),
                    rx.table.body(
                        rx.foreach(PagoState.pagos_contrato, lambda p: rx.table.row(
                            rx.table.cell(p["periodo"]),
                            rx.table.cell(p["monto"]),
                            rx.table.cell(p["fecha"]),
                            rx.table.cell(p["metodo"]),
                        ))
                    ),
                    variant="surface", width="100%"
                ),
                width="100%", background="rgba(30, 41, 59, 0.3)", border_radius="10px", padding="1em"
            ),
            width="100%", margin_top="2em", padding="1em", border="1px solid rgba(255,255,255,0.1)", border_radius="15px"
        )
    )
