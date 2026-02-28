import reflex as rx
from app.states.InformeState import InformeState

def informes_page() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.link(rx.button(rx.icon("arrow-left"), variant="ghost"), href="/"),
                rx.heading("Informes de Recaudación", size="8", color="white"),
                width="100%", align="center", padding_y="2em"
            ),
            rx.flex(
                rx.vstack(
                    rx.text("Seleccionar Período", weight="bold", color="gray"),
                    rx.hstack(
                        rx.input(
                            type="month", 
                            on_change=InformeState.set_mes_filtro,
                            value=InformeState.mes_filtro
                        ),
                        rx.button(
                            "Generar Informe", 
                            on_click=InformeState.generar_informe_financiero, 
                            color_scheme="blue"
                        ),
                    ),
                    align_items="start", width="50%"
                ),
                rx.spacer(),
                rx.card(
                    rx.vstack(
                        rx.text("TOTAL RECAUDADO", size="2", color="gray"),
                        rx.heading(
                            f"$ {InformeState.total_recaudado.to_string()}", 
                            size="7", color="green"
                        ),
                        align_items="center"
                    ),
                    variant="classic", width="40%"
                ),
                width="100%", padding="2em", background="rgba(255,255,255,0.05)", border_radius="15px"
            ),

            rx.cond(
                InformeState.pagos_informe,
                rx.box(
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell("Fecha Ingreso"),
                                rx.table.column_header_cell("Inquilino"),
                                rx.table.column_header_cell("Concepto (Mes)"),
                                rx.table.column_header_cell("Método"),
                                rx.table.column_header_cell("Monto"),
                            )
                        ),
                        rx.table.body(
                            rx.foreach(
                                InformeState.pagos_informe,
                                lambda p: rx.table.row(
                                    rx.table.cell(p["fecha_real"]),
                                    rx.table.cell(p["inquilino"]),
                                    rx.table.cell(rx.badge(p["concepto"], variant="outline")),
                                    rx.table.cell(p["metodo"]),
                                    rx.table.cell(p["monto"], weight="bold", color="green"),
                                )
                            )
                        ),
                        width="100%", variant="surface"
                    ),
                    width="100%", margin_top="2em"
                )
            ),
            spacing="4", width="95%", max_width="1200px"
        ),
        width="100%", min_height="100vh", background="linear-gradient(135deg, #1e293b 0%, #0f172a 100%)",
        display="flex", justify_content="center",
        on_mount=InformeState.generar_informe_financiero 
    )

