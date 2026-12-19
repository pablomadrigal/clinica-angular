# Fuentes editoriales

`Angular_Contenido_Web_Maestro.docx` es el documento maestro del contenido de
las páginas de servicios, tecnologías, fisioterapia, psicología, medicina
general y del perfil de especialistas.

- `build_service_pages.py` y `gen_extra_pages.py` leen este archivo párrafo por
  párrafo, por índice. **No inserte ni borre párrafos** dentro de una sección
  sin ajustar los rangos de índice en esos scripts; editar el texto de un
  párrafo existente es seguro.
- Todo cambio de texto en esas páginas se hace primero aquí y luego se
  regenera el sitio con `python3 build_service_pages.py` y
  `python3 gen_extra_pages.py`. Si el cambio se hace solo en el HTML, la
  siguiente regeneración lo borra.
- Este repositorio es **público**: el documento queda descargable por
  cualquiera. No guarde aquí borradores, comentarios internos ni datos que no
  deban publicarse.
