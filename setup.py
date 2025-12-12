from cx_Freeze import setup, Executable
import sys

# Incluye librerías que wxPython necesita
build_exe_options = {
    "packages": ["wx", "datetime"],
    "include_files": [],
    "include_msvcr": True,  # Incluye librerías de Visual C++ necesarias
}

# Configuración del ejecutable
base = None
if sys.platform == "win32":
    base = "Win32GUI"  # Esto evita que se abra la consola negra

setup(
    name="Boletas de Servicios",
    version="1.0",
    description="Gestor accesible de boletas con wxPython",
    options={"build_exe": build_exe_options},
    executables=[Executable("boletas_servicios_completo.py", base=base, target_name="Boletas.exe")],
)
