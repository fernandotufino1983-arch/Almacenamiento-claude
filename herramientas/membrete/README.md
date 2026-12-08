# Membrete de Jurix Global

Todos los escritos e informes se generan en Word con:

- **Encabezado:** logo de Jurix Global (`logo-jurix-global.png`), centrado.
- **Pie de página** (centrado, Arial 8 negrita, gris): JURIX GLOBAL - Asesoría Legal & Financiera / Ab. Mario Fernando Tufiño Valladares / abg.tufino@outlook.com / fernandotufino@hotmail.com / Telf.: 0987804294 / 0989996634 / TikTok: @jurixglobal
- **Numeración:** "Página X de Y" en cada página.
- Formato: tamaño carta, márgenes 2,54 cm superior y 3,17 cm laterales, Arial 12, texto justificado, interlineado 1,5.

## Uso

```bash
LOGO=herramientas/membrete/logo-jurix-global.png node herramientas/membrete/generar-word.js escrito.md escrito.docx
LOGO=herramientas/membrete/logo-jurix-global.png python3 -I herramientas/membrete/generar-vista.py escrito "Título"
```

Requiere el paquete npm `docx`. El texto fuente es Markdown sencillo (`**negrita**`, `*cursiva*`, `## títulos`, listas con `-` y numeradas).
