-- Deshace combos-fiestas.sql: pausa los combos de las fiestas y vuelve a mostrar los Combo 1, 2 y 3 anteriores.
update bfnails.settings s
set value = x.v, updated_at = now()
from (
  select jsonb_agg(
    case when m->>'id' in ('combo-1','combo-2','combo-3') then m || '{"active": true, "featured": true}'::jsonb
         when m->>'id' in ('caja-combo-1','caja-combo-2-ojos','caja-combo-3','caja-combo-4','caja-combo-5','caja-unas-y-pestanas')
           then m || '{"active": false, "featured": false}'::jsonb
         else m end order by n) as v
  from bfnails.settings, jsonb_array_elements(value) with ordinality t(m, n)
  where key = 'makeup'
) x
where s.key = 'makeup' and x.v is not null;
