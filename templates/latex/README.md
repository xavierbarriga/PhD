# LaTeX Thesis Template

Template completo para tesis doctoral en LaTeX.

## Compilación

### Método 1: pdflatex + bibtex

```bash
cd templates/latex
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

### Método 2: latexmk (recomendado)

```bash
cd templates/latex
latexmk -pdf main.tex
```

Para limpiar archivos auxiliares:
```bash
latexmk -c
```

## Estructura

- `main.tex` - Archivo principal
- `frontmatter/` - Material preliminar (portada, resumen, etc.)
- `chapters/` - Capítulos de la tesis
- `appendices/` - Apéndices

## Personalización

1. Edita `frontmatter/titlepage.tex` con tu información
2. Actualiza `frontmatter/abstract.tex` con tu resumen
3. Modifica los capítulos según tu contenido
4. Añade tus referencias en `../../references/bibliography.bib`

## Paquetes principales

- `geometry` - Márgenes
- `hyperref` - Enlaces e hipervínculos
- `biblatex` - Gestión de bibliografía
- `amsmath` - Matemáticas
- `graphicx` - Figuras

## Recursos

- [LaTeX Wikibook](https://en.wikibooks.org/wiki/LaTeX)
- [Overleaf Documentation](https://www.overleaf.com/learn)
- [CTAN](https://www.ctan.org/) - Comprehensive TeX Archive Network
