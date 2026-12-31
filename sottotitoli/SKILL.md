---
name: sottotitoli
description: SOTTOTITOLI DEI REEL A SCELTA — Mette i sottotitoli a un video di @aurumiles in uno degli stili salvati di Davide («tre-voci», «bagliore»). Usala quando Davide chiede i sottotitoli, nomina uno stile («metti tre-voci», «usa bagliore») o dice «come quelli di Sei forte o sei completo».
---

# Sottotitoli: scegli lo stile

| Stile | Com'è | Dove sta |
|---|---|---|
| **tre-voci** | frasi calme bianche; sulle parole chiave si alternano corsivo giallo, maiuscolo bianco, maiuscolo giallo | `stili/tre-voci/` |
| **bagliore** | riga bianca + parola chiave rossa con luce che passa | `stili/bagliore/STILE.md` |

**Ogni stile di sottotitoli che facciamo ha un nome** (Davide, 31 dic 2026): se ne nasce uno nuovo, proponi un nome, chiediglielo e aggiungilo alla tabella. **A ogni montaggio si chiede quale usare**, anche se l'ultima volta è piaciuto.

Se Davide non nomina lo stile, chiediglielo (una domanda, con questa tabella). I gusti generali stanno in `memoria/wiki/stile-montaggio-reel.md`.

## tre-voci (approvato il 29 dic 2026; reference Pinterest 987203180840955921)
- Frasi calme: Coolvetica bianco, una riga, base 1975 su 1440×2560, poi tutto il blocco sale di 90 px verso il viso.
- **Altezza (31 dic 2026, «mi piacciono molto»)**: `carica(..., alza=90)` è il valore di partenza; `alza=0` è la posizione vecchia. Oltre 90 alcune righe coprono la barba. Controlla che la bocca resti libera.
- Parole chiave, circa una frase su tre, **tre voci mescolate**: `corsivo` (Instrument Serif Italic ingrossato, giallo #FFE22E, bagliore, riga piccola bianca sopra), `maiuscolo` (NEXT ART Light sopra + Heavy bianco), `giallo` (uguale, Heavy giallo con bagliore).
- **Mai lo stesso stile su due parole chiave di fila** (Davide: non a blocchi). Il codice avvisa se succede.
- Nel maiuscolo le due righe stanno quasi attaccate (`GAP=10`); la riga sottile si disegna sopra il bagliore.

### Come si usa
1. Da una trascrizione a blocchi scrivi `frasi.json` (formato in testa a `stili/tre-voci/tre_voci.py`).
2. Montaggio completo (zoom sul viso a ogni taglio + sottotitoli + audio a −14 LUFS): `python3 script/montaggio-reel/tre-voci/monta.py video.mov frasi.json uscita.mp4 --tagli 7.55,12.23` (dalla cartella `il-tuo-os`). Esempio di `frasi.json` nella stessa cartella. In un altro script: `tre_voci.carica(...)` e `buf = tre_voci.sovrapponi(buf, t)` su fotogrammi `yuv420p10le`.
3. Controlla i fotogrammi di **tutte** le parole chiave prima del render lungo. Un render per volta, in background.
4. Video HLG: `hdr=True` (se no il giallo vira all'arancione). Video normale a 10 bit: `hdr=False` (ramo non ancora provato su un video vero).

## Dove stanno i font
In `~/montaggio-strumenti/font/`, una cartella per font. **Mai dentro la skill**: le skill vengono copiate in un repo pubblico.

| Stile | Font (cartella) | Licenza |
|---|---|---|
| tre-voci | `coolvetica/`, `next_art/`, `instrument_serif/` | Coolvetica libero per video; NEXT ART da verificare; Instrument Serif OFL |
| bagliore | `coolvetica/`, `road_rage/`, `deathrattle_bb/` | vedi `stili/bagliore/STILE.md` |

Lo stile bagliore (libass) li vuole anche installati in `~/Library/Fonts`.

## Aggiungere uno stile
Nuova cartella `stili/<nome>/` con il suo codice, una riga in tabella. I gusti nuovi vanno anche nella scheda di stile, con data.
