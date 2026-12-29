---
name: sottotitoli
description: SOTTOTITOLI DEI REEL A SCELTA — Mette i sottotitoli a un video di @aurumiles in uno degli stili salvati di Davide («tre-voci», «bagliore»). Usala quando Davide chiede i sottotitoli, nomina uno stile («metti tre-voci», «usa bagliore») o dice «come quelli di Sei forte o sei completo».
---

# Sottotitoli: scegli lo stile

| Stile | Com'è | Dove sta |
|---|---|---|
| **tre-voci** | frasi calme bianche; sulle parole chiave si alternano corsivo giallo, maiuscolo bianco, maiuscolo giallo | `stili/tre-voci/` |
| **bagliore** | riga bianca + parola chiave rossa con luce che passa | skill `../sottotitoli-bagliore/SKILL.md` |

Se Davide non nomina lo stile, chiediglielo (una domanda, con questa tabella). I gusti generali stanno in `memoria/wiki/stile-montaggio-reel.md`.

## tre-voci (approvato il 29 dic 2026; reference Pinterest 987203180840955921)
- Frasi calme: Coolvetica bianco, una riga, in basso (base 1975 su 1440×2560).
- Parole chiave, circa una frase su tre, **tre voci mescolate**: `corsivo` (Instrument Serif Italic ingrossato, giallo #FFE22E, bagliore, riga piccola bianca sopra), `maiuscolo` (NEXT ART Light sopra + Heavy bianco), `giallo` (uguale, Heavy giallo con bagliore).
- **Mai lo stesso stile su due parole chiave di fila** (Davide: non a blocchi). Il codice avvisa se succede.
- Nel maiuscolo le due righe stanno quasi attaccate (`GAP=10`); la riga sottile si disegna sopra il bagliore.

### Come si usa
1. Da una trascrizione a blocchi scrivi `frasi.json` (formato in testa a `stili/tre-voci/tre_voci.py`).
2. Nello script di montaggio: `tre_voci.carica('frasi.json', W, H, hdr=True)` e per ogni fotogramma `yuv420p10le`: `buf = tre_voci.sovrapponi(buf, t)`. Esempio completo con zoom: `261229_Sei forte o sei completo/Video e editing/lavoro/render2.py`.
3. Controlla i fotogrammi di **tutte** le parole chiave prima del render lungo. Un render per volta, in background.
4. Video HLG: `hdr=True` (se no il giallo vira all'arancione). Video normale a 10 bit: `hdr=False` (ramo non ancora provato su un video vero).

Font: `~/Library/Fonts` (Coolvetica Rg, NEXT ART Light/Heavy; la licenza di NEXT ART è da verificare) e `~/montaggio-strumenti/font/instrument_serif/` (OFL).

## Aggiungere uno stile
Nuova cartella `stili/<nome>/` con il suo codice, una riga in tabella. I gusti nuovi vanno anche nella scheda di stile, con data.
