# Trabajo Final de Maestría en Estadística

## Obtención y Procesamiento de Datos Financieros

Este repositorio contiene el código y los scripts utilizados para la obtención, limpieza y procesamiento de series temporales intradía (cortes de 15 minutos) de tres tipos de activos financieros:

- **Divisas:** USD/EUR
- **Índices bursátiles:** S&P500
- **Criptomonedas:** Bitcoin (BTC) y Ethereum (ETH)

Las series se obtienen de bases de datos financieras de acceso público, como Yahoo Finance, Investing y Binance, garantizando una cobertura temporal suficiente para la aplicación de modelos estadísticos avanzados.

### Objetivo
El objetivo de esta etapa es recolectar datos de alta calidad, realizar procesos de limpieza, normalización y, cuando sea necesario, descomposición de señales, para preparar los datos para el análisis y modelado estadístico posterior.

### Estructura del Proyecto
- **get_data/**: Scripts para la descarga y almacenamiento de datos crudos.
- **clean_data/**: Procesos de limpieza y validación de datos (eliminación de outliers, manejo de valores faltantes, validación de relaciones OHLC, etc.).
- **process_data/**: Normalización y transformación de los datos para su uso en modelos.
- **data/raw/**: Almacenamiento de datos originales descargados.
- **data/processed/**: Datos procesados y limpios.
- **data/curated/**: Datos finales listos para análisis.
- **common/**: Funciones y utilidades compartidas.

### Flujo General
1. **Descarga de datos:** Obtención de series temporales desde fuentes públicas.
2. **Limpieza:** Eliminación de duplicados, manejo de valores faltantes.
4. **Almacenamiento:** Guardado de datos en diferentes etapas para trazabilidad.

### Requisitos
- Python 3.9+
- Paquetes: ver `requirements.txt`

### Ejecución
1. Configura los parámetros en `config.yml`.
2. Ejecuta los scripts en el siguiente orden:
   - `get_data/main.py`
   - `clean_data/main.py`
   - `process_data/main.py`

### Notas
- Este repositorio corresponde únicamente a la etapa de obtención y procesamiento de datos del trabajo de grado.
- El análisis estadístico y la aplicación de modelos se desarrollarán en etapas posteriores.

---

**Autor:** Andrés Molina Escobar
**Maestría en Estadística**
**Universidad Nacional de Colombia**
**Año:** 2026
