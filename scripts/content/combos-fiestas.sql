-- Combos de las fiestas (diciembre 2026): los 6 combos en caja que muestra el anuncio pasan a la web, y los Combo 1, 2 y 3
-- anteriores se pausan para que no haya dos "Combo 1" con distinto precio. No borra nada y se puede correr más de una vez.
-- Correrlo recién cuando las fotos public/maquillaje/caja-*.webp estén publicadas. La web lo toma en 5 minutos.
update bfnails.settings s
set value = x.v, updated_at = now()
from (
  with nuevos as (select $json$
[
  {"id": "caja-combo-1", "name": "Combo 1", "description": "Base líquida Ruby Rose, polvo compacto, rubor/labial, labial Superstay, máscara 4D, delineador, delineador de labios, 3 perfiladores de cejas y 2 brochas. En cajita con tarjeta 🎁", "category": "combos", "form": "combo", "price": 25600, "image": "/maquillaje/caja-combo-1.webp", "video": null, "includes": [{"id": "base-liquida-ruby", "qty": 1}, {"id": "polvo-compacto-pink21", "qty": 1}, {"id": "rubor-magico-rimera-quince", "qty": 1}, {"id": "lip-glaze-super-stay-matte", "qty": 1}, {"id": "mascara-4d-pink21", "qty": 1}, {"id": "delineador-ojos", "qty": 1}, {"id": "perfilador-naez-x3", "qty": 1}], "hex": "#f6c3d6", "featured": true, "isNew": false, "active": true},
  {"id": "caja-combo-2-ojos", "name": "Combo 2 Ojos", "description": "Paleta de sombras ojos/cejas, gel de cejas, máscara de pestañas, lápiz delineador, delineador 2 en 1 y cepillito. En cajita con tarjeta 🎁", "category": "combos", "form": "combo", "price": 14900, "image": "/maquillaje/caja-combo-2-ojos.webp", "video": null, "includes": [{"id": "polvo-cejas-pink21", "qty": 1}, {"id": "gel-cejas-pink21", "qty": 1}, {"id": "mascara-pestanas", "qty": 1}, {"id": "delineador-pink21-x12", "qty": 1}, {"id": "delineador-liquido-lapiz-2en1", "qty": 1}, {"id": "brocha-city", "qty": 1}], "hex": "#f6c3d6", "featured": true, "isNew": false, "active": true},
  {"id": "caja-combo-3", "name": "Combo 3", "description": "Base líquida Ruby Rose, polvo traslúcido, máscara Sky High, rubor/labial y delineador 2 en 1. En cajita con tarjeta 🎁", "category": "combos", "form": "combo", "price": 19900, "image": "/maquillaje/caja-combo-3.webp", "video": null, "includes": [{"id": "base-liquida-ruby", "qty": 1}, {"id": "polvo-volati", "qty": 1}, {"id": "mascara-sky-high", "qty": 1}, {"id": "rubor-magico-rimera-quince", "qty": 1}, {"id": "delineador-liquido-lapiz-2en1", "qty": 1}], "hex": "#f6c3d6", "featured": true, "isNew": false, "active": true},
  {"id": "caja-combo-4", "name": "Combo 4", "description": "Iluminador en barra, rubor/labial, máscara Pumped, delineador, lápiz delineador, lipgloss matte, delineador de labios y 2 brochas. En cajita con tarjeta 🎁", "category": "combos", "form": "combo", "price": 21000, "image": "/maquillaje/caja-combo-4.webp", "video": null, "includes": [{"id": "iluminador-barra-rimera-quince", "qty": 1}, {"id": "rubor-magico-rimera-quince", "qty": 1}, {"id": "mascara-amarilla-pink21", "qty": 1}, {"id": "delineador-pink21-x12", "qty": 1}, {"id": "lip-gloss-brillo", "qty": 1}, {"id": "delineador-labio", "qty": 1}], "hex": "#f6c3d6", "featured": true, "isNew": false, "active": true},
  {"id": "caja-combo-5", "name": "Combo 5", "description": "Uñas press-on con kit de colocación, pestañas 50D, rubor/labial, delineador 2 en 1 y delineador de labios. En cajita con tarjeta 🎁", "category": "combos", "form": "combo", "price": 31000, "image": "/maquillaje/caja-combo-5.webp", "video": null, "includes": [{"id": "pestanas-50d-naez", "qty": 1}, {"id": "rubor-crema-magic-color", "qty": 1}, {"id": "delineador-liquido-lapiz-2en1", "qty": 1}, {"id": "lapiz-labial-lip-contour", "qty": 1}], "hex": "#f6c3d6", "featured": true, "isNew": false, "active": true},
  {"id": "caja-unas-y-pestanas", "name": "Combo uñas y pestañas", "description": "Libro de pestañas, uñas press-on y kit de colocación. En cajita con tarjeta 🎁", "category": "combos", "form": "combo", "price": 27000, "image": "/maquillaje/caja-unas-y-pestanas.webp", "video": null, "includes": [{"id": "pestanas-racimo-eyelash-bond", "qty": 1}], "hex": "#f6c3d6", "featured": true, "isNew": false, "active": true}
]
$json$::jsonb as v),
  resto as (
    select jsonb_agg(
      case when m->>'id' in ('combo-1','combo-2','combo-3') then m || '{"active": false, "featured": false}'::jsonb else m end
      order by n) as v
    from bfnails.settings, jsonb_array_elements(value) with ordinality t(m, n)
    where key = 'makeup' and m->>'id' not in (select x->>'id' from nuevos, jsonb_array_elements(nuevos.v) x)
  )
  select nuevos.v || resto.v as v from nuevos, resto
) x
where s.key = 'makeup' and x.v is not null;
