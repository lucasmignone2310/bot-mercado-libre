# Monitor de Ofertas - Mercado Libre Argentina

Herramienta personal en Python (solo lectura) diseñada para consultar el catálogo de Mercado Libre Argentina (`MLA`), monitorear precios y detectar descuentos vigentes para curación de productos recomendados.

## Alcance y funcionamiento
1. **Consulta de datos:** Peticiones autenticadas (OAuth 2.0) a la API oficial de Mercado Libre.
2. **Filtrado:** Cálculo de descuentos y descarte de publicaciones sin precio de referencia válido.
3. **Control de duplicados:** Registro local en SQLite para no repetir productos ya revisados.
4. **Curación manual:** Los enlaces de recomendación del Programa de Afiliados se generan de forma manual desde el panel oficial.

## Estado actual
En desarrollo (Fase 1: configuración de autenticación OAuth 2.0 y pruebas de lectura de catálogo).

## Configuración local
1. Instalar dependencias: `pip install -r requirements.txt`
2. Copiar `.env.example` a `.env` y completar con las credenciales propias.
3. Ejecutar: `python bot-ml.py`