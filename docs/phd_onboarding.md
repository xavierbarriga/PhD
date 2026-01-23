# Guía de Inicio - Doctorado

Esta guía te ayudará a configurar todo lo necesario para comenzar tu doctorado de forma organizada y productiva.

---

## ✅ Checklist de Inicio (Primeras 2 semanas)

### Administrativo
- [ ] Matrícula y documentación oficial completada
- [ ] Acceso a email institucional
- [ ] Tarjeta de acceso a edificios/laboratorios
- [ ] Alta en seguro médico (si aplica)
- [ ] Contrato/beca firmado
- [ ] Información sobre nóminas y pagos

### Académico
- [ ] Reunión inicial con director de tesis
- [ ] Conocer co-directores y colaboradores
- [ ] Entender requisitos del programa doctoral
  - [ ] Créditos de cursos necesarios
  - [ ] Requisitos de publicaciones
  - [ ] Formato de tesis
  - [ ] Fechas límite importantes
- [ ] Calendario de reuniones regulares establecido
- [ ] Acceso a biblioteca y recursos académicos
- [ ] Lista de cursos obligatorios/recomendados

### Técnico
- [ ] Workstation/laptop configurado
- [ ] Software esencial instalado (ver sección abajo)
- [ ] Acceso a servidores/clusters de cómputo
- [ ] Credenciales de bases de datos/APIs necesarias
- [ ] Backup automático configurado
- [ ] VPN institucional (si necesario)
- [ ] Cuenta GitHub/GitLab configurada
- [ ] Este repositorio clonado y configurado

### Social
- [ ] Tour por el departamento/instituto
- [ ] Conocer a otros doctorandos
- [ ] Localizar: cafetería, biblioteca, salas de reunión
- [ ] Unirse a canales de comunicación del grupo (Slack/Teams/etc.)
- [ ] Añadido a listas de correo relevantes

---

## 💻 Setup Técnico Esencial

### 1. Sistema Operativo y Herramientas Básicas

**Linux/Mac:**
```bash
# Git
sudo apt-get install git  # Ubuntu/Debian
brew install git          # Mac

# Build essentials
sudo apt-get install build-essential

# Otros útiles
sudo apt-get install curl wget vim tmux
```

### 2. Python Environment

**Opción A: Conda (Recomendado)**
```bash
# Instalar Miniconda
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
bash Miniconda3-latest-Linux-x86_64.sh

# Crear entorno para la tesis
cd ~/PhD
conda env create -f environment.yml
conda activate phd-thesis
```

**Opción B: venv**
```bash
python3 -m venv phd-env
source phd-env/bin/activate
pip install -r requirements.txt
```

### 3. Editor/IDE

**Opción 1: VS Code** (Recomendado para Python)
```bash
# Extensiones esenciales:
# - Python
# - Jupyter
# - GitLens
# - LaTeX Workshop
# - Markdown All in One
```

**Opción 2: PyCharm Professional** (Gratis para estudiantes)

**Opción 3: Vim/Emacs** (Para usuarios avanzados)

### 4. LaTeX

```bash
# TeX Live (Linux)
sudo apt-get install texlive-full

# MacTeX (Mac)
brew install --cask mactex

# MiKTeX (Windows)
# Descargar de https://miktex.org/
```

**Editor LaTeX:**
- Overleaf (online, colaborativo)
- TeXstudio (desktop)
- VS Code + LaTeX Workshop extension

### 5. Gestor de Referencias

**Zotero** (Recomendado)
```bash
# Instalar Zotero
# https://www.zotero.org/download/

# Plugin esencial: Better BibTeX
# Para sincronizar con bibliography.bib
```

**Alternativas:**
- Mendeley
- JabRef (para BibTeX puro)

### 6. Control de Versiones

```bash
# Configurar Git
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"
git config --global core.editor "vim"  # o tu editor preferido

# SSH keys para GitHub
ssh-keygen -t ed25519 -C "tu@email.com"
cat ~/.ssh/id_ed25519.pub  # Añadir a GitHub Settings

# Clonar este repo
git clone git@github.com:xavierbarriga/PhD.git
```

### 7. Jupyter

```bash
# Instalar Jupyter
conda install jupyter jupyterlab

# Configurar kernel
python -m ipykernel install --user --name phd-thesis --display-name "PhD"

# Lanzar
jupyter lab
```

### 8. Herramientas de Visualización

```bash
pip install matplotlib seaborn plotly
pip install pandas numpy scipy scikit-learn
```

---

## 📚 Recursos Esenciales

### Para Lectura de Papers

**Herramientas:**
- **Zotero Connector** - Guardar papers con un click
- **Scholarcy** - Resumir papers automáticamente
- **Connected Papers** - Visualizar conexiones entre papers
- **Semantic Scholar** - Buscar papers y ver citaciones

**Estrategia de lectura:**
1. Lee abstract primero
2. Mira figuras y tablas
3. Lee introducción y conclusiones
4. Lee metodología si es relevante
5. Lee completo solo papers clave

### Para Escribir

**Recursos:**
- [Academic Phrasebank](http://www.phrasebank.manchester.ac.uk/) - Frases académicas
- [Hemingway Editor](http://www.hemingwayapp.com/) - Mejorar claridad
- [Grammarly](https://www.grammarly.com/) - Corrección gramatical
- [DeepL](https://www.deepl.com/) - Traducción de calidad

**Libros recomendados:**
- "How to Write a Thesis" - Umberto Eco
- "The Craft of Research" - Booth et al.
- "Writing Science" - Joshua Schimel

### Para Presentar

**Herramientas:**
- Beamer (LaTeX)
- PowerPoint/Keynote
- Google Slides
- [reveal.js](https://revealjs.com/) (HTML presentations)

**Consejos:**
- 1 minuto por slide
- Máximo 3-4 bullets por slide
- Figuras > Texto
- Practica, practica, practica

### Para Gestión de Proyecto

**Apps útiles:**
- **Notion** - Todo-en-uno
- **Trello** - Kanban boards
- **Todoist** - Task management
- **RescueTime** - Time tracking
- **Pomodoro Timer** - Productividad

---

## 🎯 Primeros 30 Días - Plan de Acción

### Semana 1: Inmersión
- [ ] Completar setup técnico
- [ ] Leer 5 papers fundamentales del área
- [ ] Primera reunión detallada con supervisor
- [ ] Explorar código/proyectos previos del grupo

### Semana 2: Exploración
- [ ] Leer 10 papers más
- [ ] Empezar a organizar bibliografía en Zotero
- [ ] Identificar conferences y journals clave
- [ ] Reproducir un experimento de un paper clave (si aplica)

### Semana 3: Profundización
- [ ] Leer 10 papers más (total: 25)
- [ ] Crear mapa conceptual del área
- [ ] Presentación informal en grupo sobre estado del arte
- [ ] Empezar a definir problema específico

### Semana 4: Planificación
- [ ] Borrador de plan de investigación
- [ ] Identificar datasets/recursos necesarios
- [ ] Listar habilidades que necesitas desarrollar
- [ ] Planificar cursos del primer semestre

---

## 📖 Papers Clave por Área

### [Tu área] - Fundamentals
*[Añade los 10 papers más citados/importantes]*

1. Autor et al. (Año). "Título". Venue.
2. Autor et al. (Año). "Título". Venue.
3. ...

### [Tu área] - State of the Art
*[Añade papers recientes (últimos 2 años)]*

1. Autor et al. (Año). "Título". Venue.
2. Autor et al. (Año). "Título". Venue.
3. ...

### Surveys y Reviews
*[Papers que dan overview del campo]*

1. Autor et al. (Año). "Título". Venue.
2. Autor et al. (Año). "Título". Venue.

---

## 🎓 Cursos Recomendados

### Técnicos
- [ ] [Nombre de curso] - [Plataforma] - [XX horas]
- [ ] [Nombre de curso] - [Plataforma] - [XX horas]
- [ ] [Nombre de curso] - [Plataforma] - [XX horas]

### Soft Skills
- [ ] Scientific Writing
- [ ] Academic Presentation Skills
- [ ] Project Management
- [ ] Teaching Skills (si vas a dar clases)

### Plataformas útiles:
- Coursera / edX - Cursos universitarios
- Fast.ai - Deep Learning práctico
- StatQuest - Estadística visual
- YouTube - Tutoriales específicos

---

## 🌐 Comunidades y Networking

### Online
- [ ] Twitter/X académico - Seguir investigadores clave
- [ ] Reddit - r/PhD, r/GradSchool, r/[tu área]
- [ ] Discord servers de tu área
- [ ] Stack Overflow / Cross Validated

### Local
- [ ] Seminarios del departamento
- [ ] Journal clubs
- [ ] Workshops y hackathons
- [ ] Grupos de doctorandos

### Conferencias (marca las importantes en tu área)
- [ ] [Conferencia 1] - Deadline típico: [Mes]
- [ ] [Conferencia 2] - Deadline típico: [Mes]
- [ ] [Conferencia 3] - Deadline típico: [Mes]

---

## ⚠️ Errores Comunes a Evitar

### En investigación
- ❌ No leer suficiente antes de empezar a implementar
- ❌ Perfeccionismo excesivo en experimentos preliminares
- ❌ No documentar experimentos y decisiones
- ❌ Trabajar en aislamiento sin feedback
- ❌ No hacer backup del trabajo

### En escritura
- ❌ Empezar a escribir la tesis demasiado tarde
- ❌ No escribir mientras investigas
- ❌ Guardar todo para "cuando tenga tiempo"
- ❌ No pedir feedback temprano

### En gestión
- ❌ No establecer límites (work-life balance)
- ❌ Compararte constantemente con otros
- ❌ No comunicar problemas a tiempo
- ❌ Asumir que debes saber todo desde el inicio

---

## 💡 Mejores Prácticas

### Daily
- ✅ Escribir al menos 100 palabras (investigación, notas, etc.)
- ✅ Hacer commit de código/cambios importantes
- ✅ Anotar ideas y preguntas en un log

### Weekly
- ✅ Revisar progreso contra objetivos
- ✅ Leer 2-3 papers
- ✅ Actualizar progress tracker
- ✅ Reunión con supervisor (si es semanal)

### Monthly
- ✅ Revisar y actualizar plan de investigación
- ✅ Presentar en grupo de investigación
- ✅ Backup completo del trabajo
- ✅ Revisar finanzas y presupuesto

### Quarterly
- ✅ Evaluación profunda de progreso
- ✅ Ajustar timeline si necesario
- ✅ Planificar próximos 3 meses
- ✅ Actualizar CV y portfolio

---

## 🧠 Salud Mental y Bienestar

### Signos de alerta
- Ansiedad constante
- Insomnio
- Pérdida de motivación prolongada
- Procrastinación crónica
- Aislamiento social

### Recursos
- **Servicios de la universidad** - Counseling psicológico
- **Apps de meditación** - Headspace, Calm
- **Ejercicio regular** - Crucial para la salud mental
- **Comunidad** - Habla con otros doctorandos

### Consejos
- 🎯 Define horas de trabajo y respétalas
- 🎯 Toma vacaciones reales (sin laptop)
- 🎯 Mantén hobbies fuera de la investigación
- 🎯 Duerme 7-8 horas
- 🎯 Come bien y haz ejercicio
- 🎯 No glorifiques estar "ocupado"

**Recuerda:** El doctorado es un marathon, no un sprint.

---

## 📞 Contactos de Emergencia

| Servicio | Contacto | Horario |
|----------|----------|---------|
| IT Support | | |
| HR/Admin | | |
| Counseling | | |
| Supervisor | | |
| Co-supervisor | | |
| Coordinador programa | | |

---

## ✨ Reflexión Final

```
Escribe aquí por qué decidiste hacer un doctorado.
Vuelve a leer esto cuando las cosas se pongan difíciles.
```

---

## 📚 Recursos Adicionales

### Blogs y Podcasts recomendados
- The Thesis Whisperer
- PhD Comics (humor)
- PhD Talk Podcast
- [Añade específicos de tu área]

### Libros útiles
- "A PhD is Not Enough" - Peter Feibelman
- "The PhD Grind" - Philip Guo
- "Getting What You Came For" - Robert Peters

---

**¡Éxito en tu doctorado!** 🎓🚀

Recuerda actualizar este documento con tus propios aprendizajes y recursos.
