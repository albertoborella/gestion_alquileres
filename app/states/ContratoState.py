import reflex as rx
from typing import List, Optional
from datetime import date
from app.models import Contrato, Inquilino, BienAlquilado
from sqlmodel import select
from datetime import datetime

class ContratoState(rx.State):
    contratos: List[dict] = []
    is_open: bool = False

    # Listas auxiliares para los selectores del formulario
    inquilinos_opciones: List[Inquilino] = []
    bienes_opciones: List[BienAlquilado] = []
    nombres_inquilinos: List[str] = [] 
    direcciones_bienes: List[str] = []

    # Objeto para el formulario de creación/edición
    form_data: dict = {}

     # variables declaradas ...
    is_open: bool = False
    inquilino_nombre_seleccionado: str = ""
    bien_direccion_seleccionada: str = ""

    @rx.event
    def set_is_open(self, val: bool):
        """Setter explícito para abrir/cerrar el modal."""
        self.is_open = val

    @rx.event
    def set_inquilino_nombre(self, val: str):
        """Setter explícito para el select de inquilinos."""
        self.inquilino_nombre_seleccionado = val

    @rx.event
    def set_bien_direccion(self, val: str):
        """Setter explícito para el select de bienes."""
        self.bien_direccion_seleccionada = val

    @rx.event
    def get_all_contratos(self):
        """Carga todos los contratos con sus relaciones."""
        with rx.session() as session:
            query = select(Contrato)
            results = session.exec(query).all()

            self.contratos = [
            {
                "id": c.id,
                "razon_social": c.inquilino.razon_social if c.inquilino else "N/A",
                "bien_direccion": c.bien.direccion if c.bien else "N/A",
                "fecha_inicio": str(c.fecha_inicio),
                "fecha_fin": str(c.fecha_fin),
                "estado": str(c.estado.value) if hasattr(c.estado, 'value') else str(c.estado)
            }
            for c in results
        ]

    @rx.event
    def cargar_datos_formulario(self):
        """Carga los datos y llena las listas de strings para los selects."""
        with rx.session() as session:
            # 1. Traer inquilinos y extraer nombres inmediatamente
            inquilinos = session.exec(select(Inquilino)).all()
            # Usamos getattr por seguridad o acceso directo si el modelo es estándar
            self.nombres_inquilinos = [str(i.razon_social) for i in inquilinos]
            self.inquilinos_opciones = inquilinos # Guardamos para el guardado posterior
            
            # 2. Traer bienes y extraer direcciones inmediatamente
            bienes = session.exec(select(BienAlquilado)).all()
            self.direcciones_bienes = [str(b.direccion) for b in bienes]
            self.bienes_opciones = bienes
            
            # 3. Abrir el modal
            self.is_open = True

    @rx.event
    def guardar_contrato(self, data: dict):
        """Guarda un nuevo contrato en la base de datos."""
        inquilino = next((i for i in self.inquilinos_opciones if i.razon_social == data.get("inquilino_nombre")), None)
        if not inquilino:
            return rx.window_alert("Por favor, seleccione un inquilino válido.")

        bien = next((b for b in self.bienes_opciones if b.direccion == data.get("bien_direccion")), None)
        if not bien:
            return rx.window_alert("Por favor, seleccione un inmueble válido.")

        try:
            fecha_inicio = datetime.strptime(data["fecha_inicio"], "%Y-%m-%d").date()
            fecha_fin = datetime.strptime(data["fecha_fin"], "%Y-%m-%d").date()
        except (ValueError, KeyError):
            return rx.window_alert("Formato de fecha inválido o fechas incompletas.")

        if fecha_inicio >= fecha_fin:
            return rx.window_alert("La fecha de fin debe ser posterior a la de inicio.")

        # 5. Guardado en Base de Datos
        try:
            with rx.session() as session:
                nuevo_contrato = Contrato(
                    fecha_inicio=fecha_inicio,
                    fecha_fin=fecha_fin,
                    inquilino_id=inquilino.id,
                    bien_id=bien.id,
                    estado=data.get("estado", "ACTIVO")
                )
                session.add(nuevo_contrato)
                session.commit()
                # Opcional: session.refresh(nuevo_contrato)
                
            self.is_open = False 
            self.get_all_contratos()
            
        except Exception as e:
            return rx.window_alert(f"Error al guardar: {str(e)}")

    @rx.event
    def eliminar_contrato(self, id: int):
        with rx.session() as session:
            contrato = session.get(Contrato, id)
            if contrato:
                session.delete(contrato)
                session.commit()
        self.get_all_contratos()
