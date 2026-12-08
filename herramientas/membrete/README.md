# Membrete de Jurix Global

Todos los escritos e informes se generan en Word con:

- **Encabezado:** logo de Jurix Global (`logo-jurix-global.png`), centrado.
- **Pie de página:** `Tel: 0987804294 • abg.tufino@outlook.com • fernandotufino@hotmail.com`
- **Numeración:** "Página X de Y" en cada página.
- Formato: A4, Times New Roman 12, texto justificado, interlineado 1,5.

## Uso

```bash
LOGO=herramientas/membrete/logo-jurix-global.png node herramientas/membrete/generar-word.js escrito.md escrito.docx
LOGO=herramientas/membrete/logo-jurix-global.png python3 -I herramientas/membrete/generar-vista.py escrito "Título"
```

Requiere el paquete npm `docx`. El texto fuente es Markdown sencillo (`**negrita**`, `*cursiva*`, `## títulos`, listas con `-` y numeradas).
