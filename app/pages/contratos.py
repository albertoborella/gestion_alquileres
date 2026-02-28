import reflex as rx
from app.components.contrato_components import contrato_card_form
from app.components.pago_componentes import modal_cobro_contrato
from app.components.tabla_pagos_detalle import tabla_pagos_detalle
from app.states.ContratoState import ContratoState
from app.states.PagoState import PagoState

def contratos_page() -> rx.Component:
    _dummy = PagoState.is_open

    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.link(rx.button(rx.icon("arrow-left"), variant="ghost"), href="/"),
                rx.heading("Contratos de Alquiler", size="8", font_family="Montserrat", color="white"),
                rx.spacer(),
                contrato_card_form(),
                width="100%", align="center", padding_y="2em"
            ),
            rx.box(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Inquilino"),
                            rx.table.column_header_cell("Inmueble"),
                            rx.table.column_header_cell("Inicio"),
                            rx.table.column_header_cell("Fin"),
                            rx.table.column_header_cell("Estado"),
                            rx.table.column_header_cell("Acciones"),
                        )
                    ),
                    rx.table.body(
                        rx.foreach(
                            ContratoState.contratos,
                            lambda c: rx.table.row(
                                rx.table.cell(c["razon_social"]),
                                rx.table.cell(c["bien_direccion"]),
                                rx.table.cell(c["fecha_inicio"]),
                                rx.table.cell(c["fecha_fin"]),
                                rx.table.cell(
                                    rx.badge(c["estado"], color_scheme="green", variant="surface")
                                ),
                                rx.table.cell(
                                    rx.hstack(
                                        rx.button(
                                            rx.icon("circle-dollar-sign", size=18),
                                            on_click=lambda: PagoState.preparar_cobro(c),
                                            color_scheme="green", variant="soft", tooltip="Registrar Pago"
                                        ),
                                        rx.button(
                                            rx.icon("history", size=18),
                                            on_click=lambda: PagoState.ver_historial(c),
                                            color_scheme="blue", 
                                            variant=rx.cond(PagoState.contrato_id_actual == c["id"].to(int), "solid", "soft"),
                                            tooltip="Ver/Ocultar Historial"
                                        ),
                                        rx.button(
                                            rx.icon("trash-2", size=16),
                                            on_click=lambda: ContratoState.eliminar_contrato(c["id"]),
                                            color_scheme="red", variant="soft", tooltip="Eliminar contrato"
                                        ),
                                        spacing="2"
                                    )
                                )
                            )
                        )
                    ), 
                    variant="surface",
                    width="100%",
                ), 
                background="rgba(30, 41, 59, 0.5)",
                border_radius="15px",
                padding="1em",
                width="100%",
                backdrop_filter="blur(10px)",
                border="1px solid rgba(255,255,255,0.1)"
            ),
            tabla_pagos_detalle(), 
            modal_cobro_contrato(), 
            spacing="4",
            width="95%",
            max_width="1200px",
        ),
        width="100%",
        min_height="100vh",
        background="linear-gradient(135deg, #1e293b 0%, #0f172a 100%)",
        display="flex",
        justify_content="center",
        on_mount=ContratoState.get_all_contratos 
    )

