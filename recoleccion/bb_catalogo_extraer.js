// Se pega en la consola de betano.co. Baja el catálogo del Bet Builder (todos los mercados con cuotas frescas) de varios partidos.
// PARTIDOS = [[clave, slug, idEvento], ...]  →  guarda window.__cat (objeto) y devuelve {clave: nº de mercados}. Luego exportar con Blob (ver README).
(async (PARTIDOS) => {
  // desde ~22-dic-2026 las líneas Más/Menos vienen en m.tableLayout.rows[].groupSelections[].selections (m.selections queda vacío)
  const selsDe = m => { const o = [...(m.selections || [])]; const vis = new Set(o.map(s => s.id)); for (const r of (m.tableLayout && m.tableLayout.rows) || []) for (const g of r.groupSelections || []) for (const s of g.selections || []) if (!vis.has(s.id)) { vis.add(s.id); o.push(s); } return o; };
  const compact = t => { const d = JSON.parse(t).data.event; return { id: d.id, name: d.name, start: d.startTime, leida: new Date().toISOString(), allowed: d.matchComboAllowedMarketTypes,
    m: d.markets.map(m => ({ i: m.id, n: m.name, t: m.typeId, h: m.handicap, s: selsDe(m).map(s => [s.id, s.name, s.price, s.handicap, s.fullName || '']), sc: (m.scorerSelections || []).length })) }; };
  window.__cat = {}; const n = {};
  for (const [k, slug, id] of PARTIDOS) {
    const r = await fetch(`/api/cuotas-de-partido/${slug}/betbuilder/${id}/?bt=10&req=s,stnf,c,mb`, { headers: { accept: 'application/json' } });
    window.__cat[k] = compact(await r.text()); n[k] = window.__cat[k].m.length;
  }
  return n;
})
