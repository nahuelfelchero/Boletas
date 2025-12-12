  Gestor de Boletas de Servicios del Hogar

Una aplicación de escritorio simple construida con **Python** y **wxPython** para facilitar la gestión y división de los pagos de servicios (luz, agua, internet, etc.) entre dos personas en un hogar.

## 🔗 Repositorio

Puedes encontrar el código fuente de este proyecto aquí:
**[https://github.com/nahuelfelchero/Boletas.git](https://github.com/nahuelfelchero/Boletas.git)**

## 🌟 Características

* **Interfaz Gráfica (GUI):** Desarrollada con wxPython para un uso sencillo.
* **Registro de Boletas:** Permite ingresar el nombre del servicio y el importe.
* **Edición y Eliminación:** Funcionalidad para corregir o quitar servicios de la lista.
* **Cálculo Automático:** Calcula el importe **Total** y la **Mitad** que corresponde a cada persona.
* **Guardado de Historial:** Guarda el registro de la lista de servicios y el total calculado en un archivo `boletas.txt`.

## 🛠️ Requisitos

Para ejecutar esta aplicación necesitas tener Python instalado (versión 3.x recomendada).

## 🚀 Instalación y Uso (Modo Desarrollador)

Para ejecutar la aplicación directamente desde el código fuente:

1.  **Clona el repositorio:**
    ```bash
    git clone [https://github.com/nahuelfelchero/Boletas.git](https://github.com/nahuelfelchero/Boletas.git)
    cd Boletas
    ```

2.  **Crea y activa un entorno virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Linux/macOS
    venv\Scripts\activate     # En Windows
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ejecuta la aplicación:**
    ```bash
    python boletas_servicios_completo.py
    ```

## 📦 Compilación a Ejecutable con `cx_Freeze`

Para crear una versión independiente del programa (ejecutable) que se pueda usar sin necesidad de tener Python instalado, utiliza la herramienta `cx_Freeze` junto con el archivo `setup.py` incluido.

### Proceso de Compilación

1.  **Asegúrate de tener `cx_Freeze` instalado** (está incluido en el `requirements.txt`). Si no lo está, ejecútalo:
    ```bash
    pip install cx-Freeze
    ```

2.  **Ejecuta el script de configuración (`setup.py`):**
    ```bash
    python setup.py build
    ```

> **Nota:** Se incluye un archivo `setup.py` ya configurado para `boletas_servicios_completo.py`. Puedes modificarlo o crear uno nuevo si necesitas configuraciones específicas para tu entorno o plataforma.

3.  **Localiza el ejecutable:**
    El ejecutable y todas sus dependencias se encontrarán en el directorio `build/exe.PLATAFORMA-VERSION/`. Por ejemplo, en Windows, buscarás en una carpeta similar a `build/exe.win-amd64-3.11/`.

---

