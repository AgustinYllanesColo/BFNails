# Piezas para Meta Ads

Anuncios de BF Nails para Facebook e Instagram: press-on en stock y turnos de soft gel en el estudio.

## Qué hay en `out/`

| Carpeta | Formato | Medida | Para qué ubicación |
|---|---|---|---|
| `feed/` | 4:5 | 1440×1800 | Anuncio de imagen única en el feed (cada placa puede ir sola) |
| `carrusel/` | 1:1 | 1440×1440 | Tarjetas de un anuncio carrusel (5 tarjetas, en orden) |
| `stories/` | 9:16 | 1440×2560 | Stories y Reels. El texto importante queda fuera de la franja de arriba (~14 %) y la de abajo (~20 %) |

## Reglas que se respetaron

- **Sin Hello Kitty.** Es marca de Sanrio: Meta puede rechazar el anuncio o bajarlo por una denuncia. Las fotos y los recortes elegidos no la muestran, y la placa de soft gel usa un monograma "BF" con estrellas en lugar del logo con la gatita. El posteo orgánico del perfil puede seguir usando el logo de siempre.
- **Fotos reales, sin retoque de diseño.** Solo se unificó el tono (cálido y suave). Los diseños, colores y cantidad de uñas son los de cada set.
- **Precios y talles** sacados de la tabla `bfnails.designs` (sets activos con la etiqueta `stock`) el 21/12/2026. Si cambian, editarlos en `SETS` dentro de `make_ads.py` y volver a generar.

## Volver a generar

```bash
python3 marketing/meta-ads/make_ads.py
```

Necesita Python 3 con Pillow. Las fotos salen de `public/catalog/` y las tipografías (Instrument Serif e Instrument Sans, licencia SIL Open Font License 1.1) de `fonts/`.

## Pendiente: imágenes con ChatGPT

Usar ChatGPT (con la sesión de la cuenta en Chrome) como herramienta para sumar variantes con ambientación. Regla de oro: **ChatGPT no puede cambiar las uñas.** Si redibuja un set (otro color, otra forma, otra cantidad de uñas o dibujos inventados), esa imagen se descarta. Usarlo para:

1. **Fondos y ambientación** sin uñas (por ejemplo: satén rosa empolvado, flores, luz suave, superficie de mármol crema) para después poner encima las fotos reales.
2. **Escenas de producto** a partir de una foto real subida, pidiendo explícitamente que no modifique el diseño de las uñas, y revisando el resultado contra la foto original.
3. **Variantes del soft gel**: no hay fotos de trabajos de soft gel. ChatGPT **no** debe inventar manos con soft gel como si fueran trabajos del estudio; solo fondos o ilustraciones abstractas.

Nada de personajes con marca registrada (Hello Kitty, Sanrio, etc.) en lo que se genere.
