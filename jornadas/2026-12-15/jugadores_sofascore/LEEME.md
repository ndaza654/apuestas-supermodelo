# Historial por jugador · 15-dic-2026 (cobertura real)

Fuente: Sofascore `/api/v1` (últimos 10 partidos oficiales de cada equipo, mismas columnas que `sofascore_decod.py`: minutos, remates, al arco, goles, asistencias, amarillas, rojas, faltas cometidas, entradas ganadas, atajadas, entradas totales, faltas recibidas, centros, xA, rating). Leído 15-dic ≈ 04:10 Bogotá.

Partidos que **necesitan** historial (Betano ofrece mercado de jugador de estadística): Al-Hazem–Al-Qadsiah (22 jugadores), Al-Ahli–Al-Ettifaq (21), Man City–Bradford (22), Bologna–Palermo (34). El resto (4 de Copa del Rey sin jugadores, Zaragoza–Barça y América–Once con solo goleador/tarjeta) se guardó con el filtro normal pero no se usa.

Regla: once probable + dudosos. Cuando el once probable de Flashscore difiere del de Sofascore (Man City, Bologna–Palermo) se agregaron los jugadores del once de Flashscore (`sofascore/<clave>.json` → `jugadores_agregados_once_flashscore`). Sin historial (no aparecen en los últimos 10 de su equipo): Rulli, Vitor Reis, McAidoo, Oliver (City) y Samba (once de Sofascore); sus líneas no se recomiendan hasta releer el once oficial. Jugadores con menos de 7 partidos en esa ventana (poco historial): Retegui (5), Acolatse (5), Fernández N. (5) en Hazem–Qadsiah; Abdulrahman M. (5), Demiral (6), Medrán (6) en Ahli–Ettifaq; Lewis (1), Allan (5), Dias (6), Foden (6) en City; Moro (2), Heggem (3), Pessina (1), Palumbo (3) y otros en Bologna–Palermo.

Límites: Sofascore es una API no oficial; Betano liquida con Opta; «faltas recibidas» sí vienen de Sofascore (Flashscore no las trae); entradas = totales y ganadas de Sofascore, Betano cuenta totales. Si el once OFICIAL trae a alguien omitido, ese jugador queda sin historial hasta releerlo.
