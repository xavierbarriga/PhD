# Data

Este directorio contiene todos los datos utilizados en la investigación.

## Estructura

- `raw/` - Datos crudos sin procesar (solo lectura)
- `processed/` - Datos procesados y limpios listos para análisis
- `external/` - Datos de fuentes externas

## Notas importantes

- **NUNCA** modifiques los datos en `raw/`
- Documenta todos los pasos de procesamiento
- Los archivos grandes pueden no estar en el repositorio (ver `.gitignore`)
- Considera usar DVC (Data Version Control) para datasets grandes
