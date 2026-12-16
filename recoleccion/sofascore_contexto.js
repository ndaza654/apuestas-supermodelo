/* Sofascore → contexto de cada partido (torneo, ronda, estado, estadio, tabla y forma previa) en el formato de `sfctx_<día>.json`.
 * Se corre en una pestaña de www.sofascore.com DESPUÉS de sofascore_extraer.js (usa window.__sf[clave].sofa_id).
 *   (0,eval)(await (await fetch('https://raw.githubusercontent.com/ndaza654/apuestas-supermodelo/main/recoleccion/sofascore_contexto.js')).text());
 *   await sfContexto(Object.keys(window.__sf))      // → window.__SFCTX[clave] = {torneo, ut, ronda, estado, h, a, hid, aid, venue, st:[{n, rows:[{p,t,id,pj,w,d,l,gf,gc,pts}]}], pf}
 * Solo lectura; rutas del MISMO sitio (/api/v1). Se baja con window.name → navegar a sofascore.com → Blob (ver README). */
async function sfContexto(claves) {
  const W = window; W.__SFCTX = W.__SFCTX || {};
  const pausa = ms => new Promise(r => setTimeout(r, ms));
  const get = async r => { await pausa(150); const x = await fetch('/api/v1' + r); if (x.status === 403 || x.status === 429) throw new Error('HTTP ' + x.status + ': parar'); return x.ok ? x.json() : null; };
  for (const k of claves) {
    const id = (W.__sf[k] || {}).sofa_id; if (!id) { W.__SFCTX[k] = { error: 'sin sofa_id' }; continue; }
    const e = ((await get('/event/' + id)) || {}).event; if (!e) { W.__SFCTX[k] = { error: 'sin evento' }; continue; }
    const ut = e.tournament && e.tournament.uniqueTournament, s = e.season;
    const o = { torneo: ut && ut.name, ut: ut && String(ut.id), ronda: e.roundInfo || null, estado: e.status && e.status.type, h: e.homeTeam.name, a: e.awayTeam.name, hid: String(e.homeTeam.id), aid: String(e.awayTeam.id), venue: e.venue && e.venue.stadium && e.venue.stadium.name, st: null, pf: null };
    if (ut && s) { const j = await get('/unique-tournament/' + ut.id + '/season/' + s.id + '/standings/total'); if (j && j.standings) o.st = j.standings.map(g => ({ n: g.name, rows: (g.rows || []).map(r => ({ p: r.position, t: r.team.name, id: r.team.id, pj: r.matches, w: r.wins, d: r.draws, l: r.losses, gf: r.scoresFor, gc: r.scoresAgainst, pts: r.points })) })); }
    const f = await get('/event/' + id + '/pregame-form'); if (f) o.pf = f;
    W.__SFCTX[k] = o;
  }
  return Object.keys(W.__SFCTX).length;
}
