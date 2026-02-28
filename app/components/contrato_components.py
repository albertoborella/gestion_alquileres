import reflex as rx
from ..states.ContratoState import ContratoState

def contrato_card_form():
    """Modal para crear o editar contratos con setters explícitos."""
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=18), 
                "Nuevo Contrato", 
                on_click=ContratoState.cargar_datos_formulario, 
                variant="solid", color_scheme="blue", size="3",
            ),
        ),
        rx.dialog.content(
            rx.dialog.title("Gestión de Contrato", font_family="Montserrat"),
            rx.form(
                rx.vstack(
                    rx.text("Inquilino/Razon Social", size="2", mb="1"),
                    rx.select(
                        ContratoState.nombres_inquilinos,
                        placeholder="Seleccionar Inquilino",
                        name="inquilino_nombre", 
                        on_change=ContratoState.set_inquilino_nombre,
                        width="100%",
                        required=True,
                    ),
                    rx.text("Propiedad", size="2", mb="1"),
                    rx.select(
                        ContratoState.direcciones_bienes,
                        placeholder="Seleccionar Propiedad",
                        name="bien_direccion",
                        on_change=ContratoState.set_bien_direccion, # Setter explícito
                        width="100%",
                        required=True,
                    ),
                    rx.hstack(
                        rx.vstack(
                            rx.text("Fecha Inicio", size="2"),
                            rx.input(
                                type="date", 
                                name="fecha_inicio", 
                                width="100%", 
                                required=True
                            ),
                            width="100%"
                        ),
                        rx.vstack(
                            rx.text("Fecha Fin", size="2"),
                            rx.input(
                                type="date", 
                                name="fecha_fin", 
                                width="100%", 
                                required=True
                            ),
                            width="100%"
                        ),
                        width="100%", spacing="3"
                    ),
                    rx.hstack(
                        rx.button(
                            "Cancelar", 
                            variant="soft", 
                            color_scheme="gray", 
                            on_click=lambda: ContratoState.set_is_open(False), 
                            type="button"
                        ),
                        rx.button("Guardar Contrato", type="submit", color_scheme="blue"),
                        justify="end", width="100%", spacing="3", pt="2"
                    ),
                    spacing="4",
                ),
                on_submit=ContratoState.guardar_contrato,
            ),
            background_color="#1e293b",
            color="white",
            max_width="500px",
        ),
        open=ContratoState.is_open,
        on_open_change=ContratoState.set_is_open,
    )
