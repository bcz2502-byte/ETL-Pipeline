# Financial & Macro ETL Pipeline

Pipeline modular en Python que extrae series económicas y financieras desde la API de **FRED** y **Yahoo Finance**, aplica controles de calidad y transformación con `pandas` y `numpy`, y carga los datos validados en **PostgreSQL**.

## Qué hace el proyecto
- **Extracción:** descarga series diarias macroeconómicas y de mercado desde FRED (`DFII10`, `DGS10`, `T5YIE`) y Yahoo Finance (`GC=F`, `SI=F`, `^GSPC`, `DX-Y.NYB`, `^VIX`) en una ventana histórica de 10 años.
- **Calidad y transformación:** valida, limpia y filtra los datos recopilados usando `pandas` y `numpy` (normalización de fechas/tipos, control de nulos y duplicados).
- **Carga:** almacena los registros que superan las pruebas de calidad en una base de datos **PostgreSQL**.
- **Alcance actual:** enfocado en ingesta, validación y persistencia de datos.

## Estructura del proyecto
- `main.py`: punto de entrada y orquestación del pipeline.
- `extract.py`: extracción de datos desde FRED y Yahoo Finance.
- `transform.py`: limpieza y pruebas de calidad con `pandas` y `numpy`.
- `logging_config.py`: configuración centralizada de logs.
- `requirements.txt`: dependencias del proyecto.
- `.env.example`: plantilla de variables de entorno.

## Instalación y ejecución
1. Creá una cuenta en [FRED](https://fred.stlouisfed.org/).
2. Generá una API Key en [FRED API Keys](https://fredaccount.stlouisfed.org/apikeys).
3. Cloná el repositorio:
   ```bash
   git clone <url-del-repo>
   cd <carpeta-del-repo>
   ```
4. Creá y activá un entorno virtual:
   ```bash
   python -m venv .venv
   # En Linux / macOS:
   source .venv/bin/activate
   # En Windows:
   .venv\Scripts\activate
   ```
5. Instalá las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
6. Creá un archivo `.env` tomando como base `.env.example` y completá tu API Key de FRED junto con tus credenciales de PostgreSQL (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`).
7. Ejecutá el pipeline:
   ```bash
   python main.py
   ```

## Próximos pasos
- Agregar pruebas unitarias para las reglas de validación de datos.
- Incorporar manejo de reintentos ante fallos de red o límites de la API.

## Colaboraciones y reporte de bugs
Si querés proponer mejoras o encontrás algún bug, podés abrir un *Issue* en este repositorio o escribirme a `bcz2502@gmail.com` detallando el problema y los pasos para reproducirlo.
