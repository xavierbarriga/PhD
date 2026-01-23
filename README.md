# PhD Thesis - Xavier Barriga

Repositorio de código y documentación de Tesis Doctoral

## Estructura del Repositorio

```
PhD/
├── chapters/              # Capítulos de la tesis
│   ├── 01-introduction/
│   ├── 02-literature-review/
│   ├── 03-methodology/
│   ├── 04-results/
│   ├── 05-discussion/
│   └── 06-conclusions/
├── data/                  # Datos de investigación
│   ├── raw/              # Datos crudos (solo lectura)
│   ├── processed/        # Datos procesados
│   └── external/         # Datos externos
├── code/                  # Código fuente
│   ├── analysis/         # Scripts de análisis
│   ├── preprocessing/    # Preprocesamiento de datos
│   ├── visualization/    # Generación de figuras
│   └── utils/           # Utilidades
├── figures/              # Figuras por capítulo
│   ├── chapter-01/
│   ├── chapter-02/
│   └── ...
├── notebooks/            # Jupyter notebooks
├── results/              # Resultados generados
│   ├── tables/
│   ├── plots/
│   └── statistics/
├── references/           # Bibliografía y referencias
├── docs/                 # Documentación adicional
├── templates/            # Templates (LaTeX, etc.)
│   └── latex/
└── appendices/           # Apéndices de la tesis
```

## Configuración del Entorno

### Usando pip

```bash
pip install -r requirements.txt
```

### Usando Conda

```bash
conda env create -f environment.yml
conda activate phd-thesis
```

## Flujo de Trabajo

1. **Datos crudos** → `data/raw/`
2. **Procesamiento** → Scripts en `code/preprocessing/`
3. **Datos procesados** → `data/processed/`
4. **Análisis** → Scripts en `code/analysis/` o notebooks
5. **Resultados** → `results/`
6. **Visualizaciones** → `figures/`
7. **Escritura** → `chapters/`

## Reproducibilidad

Para reproducir los resultados:

```bash
# 1. Configurar entorno
conda env create -f environment.yml
conda activate phd-thesis

# 2. Ejecutar análisis
python code/preprocessing/clean_data.py
python code/analysis/main_analysis.py
python code/visualization/generate_figures.py

# 3. Compilar tesis (si usas LaTeX)
cd templates/latex
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

## Convenciones

### Git

- Commits descriptivos en español o inglés
- Ramas para features importantes
- No hacer commit de datos grandes (usar `.gitignore`)
- No hacer commit de PDFs compilados

### Código

- Código en inglés (nombres de variables, funciones, comentarios)
- Docstrings en español o inglés (consistente)
- PEP 8 para Python
- Nombres descriptivos

### Archivos

- Nombres en minúsculas con guiones bajos: `my_script.py`
- Sin espacios ni caracteres especiales
- Fechas en formato ISO: `2024-01-23`

## Bibliografía

Las referencias se gestionan en `references/bibliography.bib` usando formato BibTeX.

Gestores recomendados:
- [Zotero](https://www.zotero.org/) + [Better BibTeX](https://retorque.re/zotero-better-bibtex/)
- [Mendeley](https://www.mendeley.com/)
- [JabRef](https://www.jabref.org/)

## Recursos Útiles

### LaTeX
- [Overleaf Templates](https://www.overleaf.com/latex/templates)
- [ShareLaTeX Documentation](https://www.sharelatex.com/learn)

### Python & Data Science
- [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Seaborn Gallery](https://seaborn.pydata.org/examples/index.html)

### Escritura Académica
- [The Craft of Writing Effectively](https://www.youtube.com/watch?v=vtIzMaLkCaM)
- [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/academic-program/write-great-research-paper/)

## Licencia

[Especificar licencia si aplica]

## Contacto

Xavier Barriga - [email/contacto]

---

**Última actualización:** Enero 2026
