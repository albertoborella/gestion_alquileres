import reflex as rx
from sqlmodel import select
from typing import List, Any
from app.models import Inquilino 

class InquilinoState(rx.State):
    inquilinos: List[Inquilino] = []
    form_data: dict[str, str] = {}
    editing_id: int | None = None
    is_open: bool = False

    @rx.event
    def set_is_open(self, value: bool):
        """Define explícitamente cómo cambiar el estado del modal."""
        self.is_open = value

    @rx.event
    def set_form_data(self, value: dict[str, str]):
        """Define explícitamente cómo cambiar el diccionario completo."""
        self.form_data = value

    @rx.event
    def set_form_data_field(self, field: str, value: str):
        """Actualiza un campo específico del formulario en el estado."""
        self.form_data[field] = value

    @rx.event
    def load_inquilinos(self):
        with rx.session() as session:
            statement = select(Inquilino).order_by(Inquilino.razon_social)
            self.inquilinos= session.exec(statement).all()

    @rx.event
    def save_inquilino(self, data: dict[str, Any]):
        with rx.session() as session:
            if self.editing_id:
                # EDICIÓN
                db_inquilino = session.get(Inquilino, self.editing_id)
                if db_inquilino:
                    for key, value in data.items():
                        setattr(db_inquilino, key, value)
                    session.add(db_inquilino)
            else:
                # CREACIÓN
                nuevo = Inquilino(**data)
                session.add(nuevo)
            
            try:
                session.commit()
            except Exception as e:
                print(f"Error al guardar: {e}")
                return rx.window_alert("Error al guardar en la base de datos")

        self.is_open = False
        self.editing_id = None
        self.form_data = {}
        
        yield InquilinoState.load_inquilinos

    @rx.event
    def prepare_edit(self, inquilino: Inquilino):
        """Carga los datos del inquilino en el estado para editarlos."""
        self.editing_id = inquilino.id
        self.form_data = {
            "razon_social": inquilino.razon_social,
            "domicilio": inquilino.domicilio,
            "celular": inquilino.celular or "",
            "condicion_iva": inquilino.condicion_iva or "",
            "cuit": inquilino.cuit or "",
        }
        self.is_open = True

    @rx.event
    def cancel_edit(self):
        self.editing_id = None
        self.form_data = {}
        self.is_open = False
         