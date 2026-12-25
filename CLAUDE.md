# Portal Aplicaciones FAS (appsfas.com)

PWA estática que reúne las apps. No es oficial.
- `index.html`: el portal. `portal2/`: portal para reservistas de especial disponibilidad. `estadisticas/`: visitas e instalaciones de todas las apps.
- `.github/`: una tarea diaria guarda los totales de GoatCounter en `estadisticas/historial.json` y los sube sola a `main`.

## Reglas comunes (iguales en todos los repositorios; 25/12/2026)

### Cómo trabajar
- Responde en español, directo y sin tecnicismos. Sin preámbulos, sin contar los pasos y sin resumen final: solo el resultado y las dudas.
- Lee antes de escribir y no releas lo que no ha cambiado.
- Edita solo lo que cambia; no reescribas archivos enteros ni repitas código sin cambios.
- No decidas por tu cuenta: pregunta antes y da todas las opciones de una vez, con pros y contras.
- Si ves un error, un riesgo o una idea excesiva, dilo claramente.
- Prueba antes de dar algo por terminado. Si no puedes probarlo, dilo.

### Publicar
- `main` es lo publicado: GitHub Pages lo sube solo. No borres ni cambies `CNAME`.
- No subas ni fusiones nada en `main` sin confirmación expresa del propietario. Antes di repositorio y rama.
- En cada cambio de la app sube la versión y la caché (abajo se dice dónde); si no, no sale el aviso «Actualizar».
- Nunca guardes contraseñas ni tokens en el repositorio.
- El repositorio es público: en `CLAUDE.md`, `NOTAS.md` y los commits, ni datos personales ni nada de documentos internos.

### Botón atrás
- Desde cualquier menú, ventana o subpantalla vuelve a la pantalla anterior; nunca cierra la app.
- Solo se sale desde la pantalla de inicio y con un aviso. En web: `history.pushState` + `popstate`.

## Versión
Cada parte tiene la suya:
- Portal: `var VERSION='x.y'` en `index.html` y `portal-vX` en `sw.js`.
- `portal2/`: `var VERSION='x.y'` en su `index.html` y `portal2-vX` en su `sw.js`.
- `estadisticas/`: `estadisticas-vN` en su `sw.js`.

No cambies el formato `var VERSION='x.y'`: lo lee el aviso de actualización.

## No romper
- `estadisticas/historial.json` lo escribe la tarea diaria: no lo edites a mano. Haz `git pull` antes de subir, porque cambia todos los días.
- App nueva: añádela al portal, a `APPS` en `.github/scripts/foto_estadisticas.py`, a `estadisticas/index.html` y a `sitemap.xml` si corresponde.
