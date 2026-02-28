from typing import Any
import reflex as rx
from app.models import Inquilino
from app.states.InquilinoState import InquilinoState 

def inquilino_card_form():
    """El modal/formulario para crear o editar."""
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=18), 
                "Nuevo Inquilino", 
                on_click=InquilinoState.cancel_edit,
                variant="solid", color_scheme="blue", size="3",
            ),
        ),
        rx.dialog.content(
            rx.dialog.title("Datos del Inquilino", font_family="Montserrat"),
            rx.form(
                rx.vstack(
                    rx.input(
                        placeholder="Razón Social", 
                        name="razon_social", 
                        value=InquilinoState.form_data.get("razon_social", ""),
                        on_change=lambda v: InquilinoState.set_form_data_field("razon_social", v),
                        width="100%", required=True
                    ),
                    rx.input(
                        placeholder="CUIT", 
                        name="cuit", 
                        value=InquilinoState.form_data.get("cuit", ""),
                        on_change=lambda v: InquilinoState.set_form_data_field("cuit", v),
                        width="100%"
                    ),
                    rx.input(
                        placeholder="Condicion", 
                        name="condicion_iva", 
                        value=InquilinoState.form_data.get("condicion_iva", ""),
                        on_change=lambda v: InquilinoState.set_form_data_field("condicion_iva", v),
                        width="100%"
                    ),
                    rx.input(
                        placeholder="Domicilio", 
                        name="domicilio", 
                        value=InquilinoState.form_data.get("domicilio", ""),
                        on_change=lambda v: InquilinoState.set_form_data_field("domicilio", v),
                        width="100%", required=True
                    ),
                    rx.input(
                        placeholder="Celular", 
                        name="celular", 
                        value=InquilinoState.form_data.get("celular", ""),
                        on_change=lambda v: InquilinoState.set_form_data_field("celular", v),
                        width="100%"
                    ),
                    rx.hstack(
                        rx.button("Cancelar", variant="soft", color_scheme="gray", on_click=InquilinoState.cancel_edit, type="button"),
                        rx.button("Guardar", type="submit", color_scheme="blue"),
                        justify="end", width="100%", spacing="3"
                    ),
                    spacing="4",
                ),
                on_submit=InquilinoState.save_inquilino,
            ),
            background_color="#1e293b",
            color="white",
            max_width="450px",
        ),
        open=InquilinoState.is_open,
        on_open_change=InquilinoState.set_is_open,
    )

def inquilinos_page() -> rx.Component:
    """Esta es la función que app.py estaba buscando."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.link(rx.button(rx.icon("arrow-left"), variant="ghost"), href="/"),
                rx.heading("Inquilinos", size="8", font_family="Montserrat", color="white"),
                rx.spacer(),
                inquilino_card_form(),
                width="100%", align="center", padding_y="2em"
            ),
            rx.box(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Razón Social"),
                            rx.table.column_header_cell("CUIT"),
                            rx.table.column_header_cell("Condicion IVA"),
                            rx.table.column_header_cell("Domicilio"),
                            rx.table.column_header_cell("Acciones"),
                        )
                    ),
                    rx.table.body(
                        rx.foreach(
                            InquilinoState.inquilinos,
                            lambda i: rx.table.row(
                                rx.table.cell(i.razon_social),
                                rx.table.cell(i.cuit),
                                rx.table.cell(i.condicion_iva),
                                rx.table.cell(i.domicilio),
                                rx.table.cell(
                                    rx.button(
                                        rx.icon("pencil", size=16),
                                        on_click=InquilinoState.prepare_edit(i),
                                        variant="ghost"
                                    )
                                ),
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
            spacing="4",
            width="90%",
            max_width="1200px",
        ),
        width="100%",
        min_height="100vh",
        background="linear-gradient(135deg, #1e293b 0%, #0f172a 100%)",
        display="flex",
        justify_content="center",
        on_mount=InquilinoState.load_inquilinos
    )

