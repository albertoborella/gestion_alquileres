import shutil
import os
from datetime import datetime

# --- CONFIGURACIÓN ---
# Elegí una carpeta fuera de tu proyecto para que sea un verdadero respaldo
# Ejemplo: /home/usuario/BackupsAlquileres o C:/BackupsAlquileres
CARPETA_BACKUP = os.path.expanduser("~/Backups_Gestion_Alquileres")

def ejecutar_backup_si_es_real(db_url):
    # 1. Solo actuar si la base de datos es la REAL
    if "alquileres.db" not in db_url:
        return

    # 2. Limpiar la URL para obtener el nombre del archivo
    nombre_db = db_url.replace("sqlite:///", "")
    
    if not os.path.exists(nombre_db):
        print(f"⚠️ No se encontró {nombre_db} para respaldar.")
        return

    # 3. Crear la carpeta de backups si no existe
    if not os.path.exists(CARPETA_BACKUP):
        os.makedirs(CARPETA_BACKUP)
        print(f"📁 Carpeta de backups creada en: {CARPETA_BACKUP}")

    # 4. Generar nombre con fecha y hora: alquileres_20231027_1530.db
    ahora = datetime.now().strftime("%Y%m%d_%H%M")
    nombre_backup = f"alquileres_{ahora}.db"
    ruta_destino = os.path.join(CARPETA_BACKUP, nombre_backup)

    # 5. Copiar el archivo
    try:
        shutil.copy2(nombre_db, ruta_destino)
        print(f"✅ Backup REAL realizado con éxito: {nombre_backup}")
    except Exception as e:
        print(f"❌ Error al realizar el backup: {e}")
