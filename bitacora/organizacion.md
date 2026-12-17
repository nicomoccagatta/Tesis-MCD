# Organización de cada entrega

Reglas de cómo se arma cada entrega en `bitacora/bitacora.html`, de ahora en más. Al editar la bitácora, seguir este archivo. Si el usuario define una regla nueva, agregarla acá en el momento.

## Cabecera fija

Este bloque se mantiene igual en todas las entregas. No cambiar textos, orden ni estilos.

Arriba, la portada (una sola, visible en cada página):

- Eyebrow: `Maestría en Ciencia de Datos · ITBA · Bitácora de tesis`
- Título: `Efecto causal de las migraciones de tecnología frontend sobre la experiencia de usuario real`
- Bajada del panel longitudinal (HTTP Archive + Chrome UX Report, diferencias en diferencias).
- `Alumno: Moccagatta, Nicolás · Leg. 106396` · `Director: Ariel Olaf Salgado Corrado` · `Co-Director: Carlos Sarraute`

Debajo, la fila de la entrega y su título:

```html
<section id="entrega-N" class="entrega" data-titulo="Entrega N" data-fecha="YYYY-MM-DD" data-estado="En curso">
  <div class="entrega-cab"></div>
  <h2>Título de la entrega</h2>
  <div class="sec-meta">Formato de entrega: esta bitácora</div>
```

`entrega-cab` lo completa el script: número, fecha (`XX/XX` si `data-fecha` está vacío) y el badge. No armar esa fila a mano.

Después de la cabecera, el trabajo del período va en un `<details class="trabajo">` cerrado. El título es el `<summary>`: "Trabajo desde la entrega anterior" (en la entrega 1, "Trabajo previo a la entrega").

Los ítems salen de `bitacora/changelog.md`. Cada avance se anota ahí, en la entrega que corresponde, con su fecha. `armar_bitacora.py` copia esa lista al HTML, del más reciente al más viejo. El mismo día conserva el orden del changelog. Un ítem sin fecha queda al final. No se redacta en el HTML ni se reconstruye de memoria.

## Estilo

Cada bloque: título, una descripción de una o dos líneas, subtítulos y, bajo cada uno, una lista de bullets con el dato. Sin párrafos de procedimiento. El dato va con el contexto para leerlo, sin desarrollo largo. El detalle está en `CLAUDE.md`.

La grilla de cambios de la entrega 6 es la de la entrega 5, fija en Wappalyzer + aurora, sin el selector de fuente. El resto de los controles queda. «Qué tecnologías entran y salen», las migraciones, las tecnologías asociadas y el ΔLCP van plegados: el título y una flecha, el mismo contenido que en la entrega 5. El gráfico de LCP en el tiempo usa esos mismos filtros y ese orden, y dibuja los primeros sitios de la lista. Al pasar el cursor se muestra solo la línea más cercana. La lista tiene una casilla para marcar o desmarcar todos los sitios. El de LCP respecto del inicio tiene sus propios filtros y su propia lista, y divide cada mes por el p75 del primer mes con dato. Los dos marcan cada cambio de tecnología con una línea vertical del color del sitio. El histograma de variación de LCP usa el mismo Δ para los sitios con cambio y para los que no. Su eje horizontal nombra el intervalo de cada barra, en segundos. «Tesis» abre el PDF del documento escrito en otra pestaña. La ruta es relativa al repositorio.

Los histogramas de Δ LCP de la entrega 7 usan el Δ mes a mes (LCP del mes menos el del mes anterior; hasta 11 por sitio en 2025). Cada Δ válido entra al histograma. Hay uno con todos los sitios y otro que parte sitios con cambio de tecnología frente a sin cambio (clasificación a nivel sitio: si cambió en 2025, todos sus Δ van al grupo «con cambio»). Hay tres sets de filtros independientes (Sale → Entra, tipo y versión): uno para «Sitios del filtro» / «Todos los sitios», otro para «Filtro frente a sin cambio» / «Con cambio y sin cambio», y otro para «Δ alrededor del cambio». En «Todos los sitios» hay además un dropdown Sitio (host) solo con orígenes que cumplen Tipo y Sale → Entra; «Todos» deja el agregado de ese filtro. Los atajos de cada set listan pares frecuentes (≥ 10) del tipo elegido. El de alrededor del cambio toma solo los Δ del mes del cambio y hasta x−1 siguientes (x = 1–3, default 1). Después de los histogramas va «Lectura de los Δ» (cifras descriptivas de con/sin cambio, ventana del evento y pares frecuentes). «Paper ASAID» y el roadmap al CFP del 31/03/2027 cierran la entrega. El cronograma del estado actual tiene dos vistas (seg-btn): Plan original primero y por defecto (el del documento escrito, sin tocar), y Actualizado (lo hecho en la bitácora hasta el 18/12, el roadmap ASAID y el tramo final de tesis).

## Badge

- Mientras se arma la entrega y el día de la presentación, el badge dice **En curso** (`data-estado="En curso"`).
- **Presentada** solo cuando el usuario avisa que ya presentó. Ahí se pone `data-estado="Presentada"`.
- No pasar el badge a Presentada el día de la reunión ni antes del aviso.

## Índice

Cada entrega del índice lateral se pliega. Al abrir esa entrega se muestran sus subsecciones. El control no cambia de página.

## Lo que se mostró

Si la entrega se dio con un deck de `Presentaciones/`, el cuerpo reproduce esas diapositivas: las mismas tablas, las mismas cifras y los mismos gráficos. No se agregan cortes, columnas ni secciones que no se hayan mostrado. Una cifra corregida después se muestra vigente, con una nota de lo presentado y de cuándo se corrigió. "Trabajo desde la entrega anterior" sigue siendo el registro del período.

## Anexos

El glosario es un anexo. Define los términos tal como se usan en la bitácora, en grupos, cada uno con una línea. Tecnología, framework y librería van primero, porque el catálogo de Wappalyzer les da otro sentido. No agrega términos que la bitácora no use.

## Un PR por entrega

- Cada entrega tiene su propio PR. No mezclar dos entregas en el mismo PR.
- El PR no se mergea desde acá. Con el badge en Presentada, el usuario mergea.
