# Contributing Guidelines

Esta guía describe las mejores prácticas para trabajar en este repositorio.

## Flujo de Trabajo con Git

### Branches

- `main` - Rama principal, siempre estable
- `develop` - Rama de desarrollo activo
- `feature/nombre` - Ramas para nuevas características
- `fix/nombre` - Ramas para correcciones

### Commits

Usa mensajes descriptivos y concisos:

```
tipo: breve descripción

Descripción más detallada si es necesaria.

- Cambio específico 1
- Cambio específico 2
```

Tipos de commit:
- `feat:` - Nueva característica
- `fix:` - Corrección de bug
- `docs:` - Documentación
- `style:` - Formato, sin cambios de código
- `refactor:` - Refactorización de código
- `test:` - Añadir tests
- `chore:` - Mantenimiento

Ejemplo:
```
feat: add data preprocessing pipeline

- Implement data cleaning functions
- Add validation checks
- Create unit tests
```

## Estructura de Código

### Python

- Sigue PEP 8
- Usa type hints cuando sea apropiado
- Documenta funciones con docstrings
- Mantén funciones pequeñas y enfocadas

Ejemplo:

```python
def process_data(df: pd.DataFrame, threshold: float = 0.5) -> pd.DataFrame:
    """
    Process the input DataFrame by applying filtering and transformation.

    Args:
        df: Input DataFrame to process
        threshold: Filtering threshold (default: 0.5)

    Returns:
        Processed DataFrame

    Raises:
        ValueError: If threshold is not in range [0, 1]
    """
    if not 0 <= threshold <= 1:
        raise ValueError("Threshold must be between 0 and 1")

    # Processing logic here
    return df
```

### Notebooks

- Usa nombres numerados: `01_name.ipynb`, `02_name.ipynb`
- Incluye una celda de descripción al inicio
- Limpia outputs antes de commit (considera usar `nbstripout`)
- Convierte notebooks importantes a scripts

## Testing

- Escribe tests para funciones críticas
- Usa `pytest` para testing
- Coloca tests en directorio `tests/`
- Usa nombres descriptivos: `test_function_name.py`

## Documentación

- Mantén README actualizado
- Documenta decisiones importantes
- Añade comentarios para código complejo
- Actualiza docstrings cuando cambies funciones

## Pre-commit Checklist

Antes de hacer commit:

- [ ] El código sigue las convenciones de estilo
- [ ] Se han añadido/actualizado tests si es necesario
- [ ] La documentación está actualizada
- [ ] Los notebooks están limpios (outputs eliminados)
- [ ] No hay datos sensibles o credenciales
- [ ] No hay archivos grandes sin .gitignore

## Revisión de Código

Si trabajas en equipo:

- Solicita revisión para cambios importantes
- Responde constructivamente a comentarios
- Verifica que los tests pasen
- Asegura que la documentación es clara
