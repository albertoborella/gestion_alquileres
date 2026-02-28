from typing import Any
import reflex as rx
from app.models import BienAlquilado
from app.states.BienState import BienState 

def bien_card_form():
    """El modal/formulario para crear o editar."""
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=18), 
                "Nuevo Bien", 
                on_click=BienState.cancel_edit,
                variant="solid", color_scheme="blue", size="3",
            ),
        ),
        rx.dialog.content(
            rx.dialog.title("Datos del Inmueble", font_family="Montserrat"),
            rx.form(
                rx.vstack(
                    rx.input(
                        placeholder="Dirección", 
                        name="direccion", 
                        value=BienState.form_data.get("direccion", ""),
                        on_change=lambda v: BienState.set_form_data_field("direccion", v),
                        width="100%", required=True
                    ),
                    rx.input(
                        placeholder="Descripcion", 
                        name="descripcion", 
                        value=BienState.form_data.get("descripcion", ""),
                        on_change=lambda v: BienState.set_form_data_field("descripcion", v),
                        width="100%"
                    ),
                    rx.input(
                        placeholder="Observaciones", 
                        name="observaciones", 
                        value=BienState.form_data.get("observaciones", ""),
                        on_change=lambda v: BienState.set_form_data_field("observaciones", v),
                        width="100%"
                    ),
                    rx.hstack(
                        rx.button("Cancelar", variant="soft", color_scheme="gray", on_click=BienState.cancel_edit, type="button"),
                        rx.button("Guardar", type="submit", color_scheme="blue"),
                        justify="end", width="100%", spacing="3"
                    ),
                    spacing="4",
                ),
                on_submit=BienState.save_bien,
            ),
            background_color="#1e293b",
            color="white",
            max_width="450px",
        ),
        open=BienState.is_open,
        on_open_change=BienState.set_is_open,
    )

def bienes_page() -> rx.Component:
    """Esta es la función que app.py estaba buscando."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.link(rx.button(rx.icon("arrow-left"), variant="ghost"), href="/"),
                rx.heading("Bienes Inmuebles", size="8", font_family="Montserrat", color="white"),
                rx.spacer(),
                bien_card_form(),
                width="100%", align="center", padding_y="2em"
            ),
            rx.box(
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell("Dirección"),
                            rx.table.column_header_cell("Descripción"),
                            rx.table.column_header_cell("Observaciones"),
                            rx.table.column_header_cell("Acciones"),
                        )
                    ),
                    rx.table.body(
                        rx.foreach(
                            BienState.bienes,
                            lambda i: rx.table.row(
                                rx.table.cell(i.direccion),
                                rx.table.cell(i.descripcion),
                                rx.table.cell(i.observaciones),
                                rx.table.cell(
                                    rx.button(
                                        rx.icon("pencil", size=16),
                                        on_click=BienState.prepare_edit(i),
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
        on_mount=BienState.load_bienes
    )