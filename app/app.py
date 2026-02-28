import reflex as rx
from app.pages.bienes import bienes_page
from app.pages.contratos import contratos_page
from app.pages.inquilinos import inquilinos_page
from app.pages.informes import informes_page
from rxconfig import config


def index() -> rx.Component:
    card_style = {
        "width": "180px", 
        "height": "100px", 
        "padding": "1em",
        "_hover": {"transform": "scale(1.05)", "transition": "0.2s"},
        "cursor": "pointer",
    }
    return rx.center(
        rx.vstack(
            rx.heading(
                "Gestión de Alquiler de Inmuebles", 
                font_family="Montserrat",
                size="9", 
                margin_bottom="0.5em",
                color="white",
                text_shadow="2px 2px 4px rgba(0,0,0,0.3)"
            ),
            rx.hstack(
                rx.link(
                    rx.card(
                        rx.vstack(
                            rx.icon("house", size=30),
                            rx.heading("Bienes", size="4"),
                            align="center",
                        ),
                        style=card_style,
                    ),
                    href="/bienes",
                ),
                rx.link(
                    rx.card(
                        rx.vstack(
                            rx.icon("users", size=30),
                            rx.heading("Inquilinos", size="4"),
                            align="center",
                        ),
                        style=card_style,
                    ),
                    href="/inquilinos",
                ),
                rx.link(
                    rx.card(
                        rx.vstack(
                            rx.icon("file-text", size=30),
                            rx.heading("Contratos", size="4"),
                            align="center",
                        ),
                        style=card_style,
                    ),
                    href="/contratos",
                ),
                rx.link(
                    rx.card(
                        rx.vstack(
                            rx.icon("bar-chart-3", size=30),
                            rx.heading("Informes", size="4"),
                            align="center",
                        ),
                        style=card_style,
                    ),
                    href="/informes",
                ),
                spacing="6",
                justify="center",
            ),
            align="center",
        ),
        width="100%",
        height="100vh",
        # Un degradado entre azul oscuro y petróleo
        background="linear-gradient(135deg, #1e293b 0%, #0f172a 100%)",
    )

app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com",
    ],
)

app.add_page(index)
app.add_page(inquilinos_page, route="/inquilinos")
app.add_page(bienes_page, route="/bienes")
app.add_page(contratos_page, route="/contratos")
app.add_page(informes_page, route="/informes")

