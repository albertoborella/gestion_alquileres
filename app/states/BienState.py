import reflex as rx
from sqlmodel import select
from typing import List, Any
from app.models import BienAlquilado

class BienState(rx.State):
    bienes: List[BienAlquilado] = []
    form_data: dict[str, str] = {}
    editing_id: int | None = None
    is_open: bool = False 

     # --- SETTERS EXPLÍCITOS ---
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
    def load_bienes(self):
        with rx.session() as session:
            statement = select(BienAlquilado).order_by(BienAlquilado.direccion)
            self.bienes= session.exec(statement).all()

    @rx.event
    def save_bien(self, data: dict[str, Any]):
        with rx.session() as session:
            if self.editing_id:
                # EDICIÓN
                db_bien = session.get(BienAlquilado, self.editing_id)
                if db_bien:
                    for key, value in data.items():
                        setattr(db_bien, key, value)
                    session.add(db_bien)
            else:
                # CREACIÓN
                nuevo = BienAlquilado(**data)
                session.add(nuevo)
            try:
                session.commit()
            except Exception as e:
                print(f"Error al guardar: {e}")
                return rx.window_alert("Error al guardar en la base de datos")

        # LIMPIEZA TOTAL
        self.is_open = False
        self.editing_id = None
        self.form_data = {}
        # RECARGA
        yield BienState.load_bienes


    @rx.event
    def prepare_edit(self, bien: BienAlquilado):
        """Carga los datos del bien en el estado para editarlos."""
        self.editing_id = bien.id
        # Esto permite que los inputs tengan defaultValue={BienState.form_data["direccion"]}
        self.form_data = {
            "direccion": bien.direccion,
            "descripcion": bien.descripcion,
            "observaciones": bien.observaciones,
        }
        self.is_open = True

    @rx.event
    def cancel_edit(self):
        self.editing_id = None
        self.form_data = {}
        self.is_open = False
        
