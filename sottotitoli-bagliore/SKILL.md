---
name: sottotitoli-bagliore
description: SOTTOTITOLI ROSSI CON BAGLIORE — Genera i sottotitoli «riga bianca + parola chiave rossa che brilla» (stile reference Pinterest 753438212701653184) per i video di @aurumiles: font Coolvetica bianco, parole rosse in Road Rage / DeathRattle BB alternati, alone morbido e luce che passa sulla parola, rosso solo sulle parole importanti. Usala quando Davide chiede sottotitoli con l'effetto bagliore, «come la reference», o per il video «Video per montaggio» (corso GabrySolution parte 1). Si affianca a `montaggio-reel` (che ha il metodo generale); qui sta solo questo stile di sottotitoli.
---

# Sottotitoli rossi con bagliore

Definizione approvata da Davide il 16 dic 2026 (video «Video per montaggio», parte 1). Genera un file `.ass` da bruciare con `ffmpeg-full` (`/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg`, filtro `subtitles=`). I gusti di Davide si cambiano nel `config.json`, non nel codice.

## Come si usa
1. Scrivi i gruppi di parole con i tempi (da una trascrizione a blocchi). Un gruppo = riga piccola + parola chiave (l'ultima).
2. Segna con `true` le parole **rosse** e con `false` le altre. Copia `esempio/config_corso_parte1.json` e cambia i gruppi.
3. `python3 genera_sottotitoli.py config.json sottotitoli.ass`
4. Aggancia il file al filtro del video (`esempio/montaggio_zoom_e_render.py`: zoom alterno 10% sul viso + sottotitoli + encode `libx265 -crf 14 -pix_fmt yuv420p10le -tag:v hvc1`, audio copiato). Un solo render per volta, in background (supera i 2 minuti).
5. Controlla 6–8 fotogrammi prima del render lungo (`-ss` **dopo** `-i`).

## Cosa c'è dentro (e perché)
- **Font bianco: Coolvetica Rg**, 150 px su video 1440×2560. Scartati da Davide: Bebas Neue, NEXT ART, X360, Fluctuation, Boris Black Bloxx.
- **Font rossi: Road Rage e DeathRattle BB, alternati** (gruppo pari = Road Rage, dispari = DeathRattle). Scartati: Santa in Christmas, The Last Shuriken, Act of Rejection, Gang of Three, Stranger Things, Farmhouse. Con DeathRattle la riga bianca sta 15 px più in alto. *Road Rage rende male su parole lunghe e sottili («debolezza»: illeggibile).*
- **Rosso**: pieno `#F51B1B` (BGR `&H001B1BF5`), **non** evidenziato né rosato. Bordo scuro sottile (2,5 px, `&H00180418`), meno marcato di prima. Alone morbido (`\blur18`, alpha 60).
- **La luce (il «bagliore»)**: come nella reference, un riflesso leggero che passa da sinistra a destra su ogni parola rossa. Non è bianco forte: rende il rosso un po' più chiaro verso il bianco (`#FF9A9A`). Fatto con 9 bande annidate molto trasparenti (alpha `&HEA`) con `\clip` che si muove in 0,6 s, partendo 0,10 s dopo l'ingresso. Bordo morbido simulato dalle bande sovrapposte (libass ha solo bordi netti).
- **Grandezza**: la parola rossa **non è mai più grande di «bontà»/«mani»** (max 767×323 px a 1440): il corpo si calcola misurando la parola con libass vero (le metriche PIL sbagliano, ogni font scala diverso).
- **Distanza dalla riga bianca**: la cima della parola rossa sta al massimo 35 px sotto la base della riga bianca. Una parola piccola («debolezza») sale verso la riga invece di restare staccata.
- **Rosso solo sulle parole importanti** (come la reference: nel suo video il rosso c'è in 3 momenti su 11,6 s, circa un quarto del tempo, sul numero «$30,000»). Le altre frasi sono **una sola riga bianca** (Coolvetica 180) senza parola rossa. Nel video della parte 1: rosse 9 su 23 (uccidere, paura, mani, male, debolezza, mani, bontà, forte, paura?).
- Entrata: dissolvenza 40 ms + piccolo scatto 90%→100% in 130 ms.

## Trappole
- libass: i font con variante si chiamano per nome PostScript; il corpo `\fs` cambia da font a font; `\clip` animato con `\t` funziona.
- `ffmpeg` standard non ha `ass`/`subtitles`: serve `ffmpeg-full`. Il formato 1440×2560 a 60 fps si tiene così com'è (Davide: «per non perdere qualità»).
- Su macOS `sed -i` vuole `''`: per modificare file usa Python.
- Il test della luce nei fotogrammi fermi può non mostrarla (è breve): guarda un fotogramma intorno a 0,25–0,45 s dopo l'inizio del gruppo.

## Licenze (da ricordare a Davide, scelta sua)
- **Coolvetica**: libero per video. **DeathRattle BB** (Blambot): gratuito solo per fumetti indipendenti e uso non-profit; per uso commerciale non-fumetto serve licenza. **Road Rage**: nessun file di licenza nella cartella, da verificare. I file originali sono in `~/montaggio-strumenti/font/<nome>/`, installati in `~/Library/Fonts`. Davide ha già deciso (4 dic) di usare font «solo uso personale» sotto la sua responsabilità: non richiederlo a ogni video, ma citare queste due al primo uso pubblico.

## Dopo il lavoro
Gusti nuovi (colore, font, quante parole rosse) → `memoria/wiki/stile-montaggio-reel.md` (con data) + riga in `memoria/wiki/log.md`; cambia i valori nel config, non qui.
