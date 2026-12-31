---
name: montaggio-reel
description: MONTAGGIO REEL — Monta un reel di @aurumiles dal girato col telefono al file finale (tagli, zoom sul viso, sottotitoli nello stile scelto (skill `sottotitoli`), B-roll da Pexels, grafiche animate, effetti sonori, mix) nello stile di Davide. Usala quando Davide dice «monta questo reel», «usa il prompt di montaggio del corso», chiede di montare un video o una clip, o mette un video nella cartella `Video e editing`. I gusti stanno in `memoria/wiki/stile-montaggio-reel.md`: leggili sempre prima, non stanno qui.
---

# Montaggio reel

Questa skill è il **metodo**. I **gusti** di Davide (colori, font, posizioni, cosa gli piace e cosa no) stanno in `memoria/wiki/stile-montaggio-reel.md` e cambiano nel tempo: leggili ogni volta, non copiarli qui.

## Domande all'inizio, a ogni montaggio (Davide, 31 dic 2026)
Prima di lavorare chiedi sempre, anche se la risposta sembra ovvia:
1. **Per chi è il video** e dove lo usa.
2. **Quali sottotitoli** vuole: elenca per nome gli stili salvati (tabella nella skill `sottotitoli`).
3. **Se vuole il metodo di prova** (sotto) per le grafiche e le scene con più scelte.

## Metodo di prova (Davide, 31 dic 2026: «voglio vedere più scelte, ragionare e capire cosa è meglio fare»)
Sostituisce, per chi lo sceglie, il «una grafica alla volta, si costruisce solo quella scelta» più sotto.
1. Proponi dove vanno le grafiche (momento, frase, idea), poi per **ogni punto tre proposte A, B, C davvero diverse**: per esempio una sulla persona (dietro la testa o sopra), una che la divide o la affianca, una a tutto schermo.
2. Le proposte sono **clip vere da guardare**, non descrizioni: pochi secondi ciascuna, sul suo video, con voce e sottotitoli, 1080×1920 a 30 fps, codice in basso a sinistra (1A, 1B…). In `grafiche-prove/`, più un unico video `tutte-le-N-prove.mp4`.
3. Consegna con una tabella A/B/C, **quale sceglieresti e perché** (cosa si capisce meglio, se perde il viso, quanto pesa), e le cose da controllare: affermazioni scritte sullo schermo che lui non ha detto o non sono vere, qualità del materiale.
4. Lui sceglie per punto (anche con correzioni); **solo le scelte** si rifanno alla qualità piena e si montano.

Trappole del metodo: la testa cambia altezza da un tratto all'altro (guarda i fotogrammi: parole e numeri dietro la testa possono sparire, allora vanno davanti); dove la grafica dice già le parole, i sottotitoli si spengono; lo screenshot di Chrome a volte si blocca su un fotogramma (limite di tempo e ripresa da quel fotogramma). Ultimo modello: `~/montaggio-strumenti/modelli/261230_talento-prove/`.

## Schermo diviso (31 dic 2026)
**Va molto di moda ora** (detto da Davide). Lui che parla sopra, la clip sotto, riga gialla in mezzo, sottotitoli sulla giuntura. Provato come 3B sul reel del talento: non scelto, ma **da riproporre** nei prossimi video.

## Prima di cominciare
1. Leggi `memoria/wiki/stile-montaggio-reel.md` (i gusti, con date) e le «Aperto» in fondo a ogni sezione: sono domande da fare.
2. Leggi `memoria/wiki/come-lavoriamo.md` (sezione reel) e `memoria/wiki/fratture-del-video.md` (gancio, prima immagine, chiusura).
3. Il video sta in una cartella `Video e editing/` dentro la cartella del reel. **Lavora solo lì** (Davide la crea apposta; la sessione si sposta in quella cartella, con il suo ok). Crea `originali` (sola lettura), `lavoro`, `consegna` e `lavoro/stato.md`.
4. **Strumenti condivisi** in `/Users/davidemilesi/montaggio-strumenti/` (fuori dalle cartelle dei reel, per non ripesare 1,5 GB a ogni video): `modelli/` (trascrizione `ggml-large-v3-turbo.bin` e RNNoise `sh.rnnn`), `font/` (Anton, Inter), `playwright/` (libreria per le grafiche). Nel reel nuovo non si riscaricano: si collegano con `ln -s /Users/davidemilesi/montaggio-strumenti/modelli lavoro/modelli`, lo stesso per `font`, e `ln -s /Users/davidemilesi/montaggio-strumenti/playwright/node_modules lavoro/grafiche/node_modules` (con `package.json` copiato in `lavoro/grafiche`). Se il sistema chiede un ok per leggere quella cartella, spiegalo a Davide. Se mancano, avvisalo prima di scaricare.
5. I prompt del corso GabrySolution sono in `prompt/montaggio-reel-1-reel-base.md` e `prompt/montaggio-reel-2-broll-grafiche-musica.md` (testo originale, non modificarli). Seguili passo per passo, con le loro domande una alla volta; i valori dello stile vengono dalla pagina di stile.

## Il flusso (script in `script/montaggio-reel/`, da copiare in `lavoro/` e adattare)
1. **Strumenti**: `ffmpeg-full` (`/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg`), whisper.cpp con modello `large-v3-turbo`, RNNoise `sh.rnnn`, OpenCV, `playwright-core` con il Chrome già installato. Dire cosa pesano e aspettare l'ok prima di installare o scaricare.
2. **Trascrizione per blocchi** (`trascrivi-segmenti.py`): silenzi con `silencedetect`, ogni blocco di parlato trascritto da solo. Tabella dei tagli da far approvare.
3. **Video**: viso con Vision (`viso.swift`), tagli e zoom (`fase1-video.py`). **Audio**: `fase2-audio.py`.
4. **Sottotitoli**: prima scegli lo stile con la skill `sottotitoli` (con `tre-voci` zoom, sottotitoli e audio si fanno insieme con `script/montaggio-reel/tre-voci/monta.py`). Per il vecchio stile oro/bianco: `fase3-sottotitoli.py` (gruppi scritti a mano: la parola chiave è l'ultima), `fase4-ass.py` e, con le scene a tutto schermo, `fase4b-ass-v3.py`.
5. **B-roll**: `fase5-broll.py`. **Grafiche**: `grafiche/gancio.html`, `grafiche/scene.html` con `render-*.mjs`, `mask.swift` per il ritaglio della persona; composizione con `fase6-grafiche.py`.
6. **Effetti e mix**: `fase7-sfx.py` (effetti da zero), `fase8-mix.py` (voce, effetti, eventuale musica, −14 LUFS).
7. **Testi** (`consegna/testi.md`) con affermazioni presenti nella trascrizione, nessuna pubblicazione.

**Stili di sottotitoli salvati** (`tre-voci`, `bagliore`): skill `sottotitoli`, si sceglie per nome.

## Grafiche e revisioni (tre regole dal metodo di Lorenzo Cannas, ok di Davide il 2 dic 2026)
Si aggiungono ai prompt di GabrySolution, che restano intatti. Metodo completo: `prompt/video-animato-da-voce.md`.
1. **Tre proposte per ogni grafica, A, B e C** (al posto della singola idea del punto B1; con il metodo di prova qui sopra si vedono tutte e tre in video). Per ognuna: cosa si vede, cosa si muove, su quale parola succede, come entra e come esce. Una grafica alla volta, e si costruisce solo quella scelta. Le tre devono essere davvero diverse.
2. **Una sola cosa da leggere per volta.** In ogni istante c'è un elemento principale; il resto sta dietro (più piccolo, più tenue, o entra dopo). Si controlla sui fotogrammi.
3. **Revisioni: cosa si vede + come si chiama + quanto + perché.** Davide può dire la nota come gli viene: la traduci tu in questa forma (sincronizzazione, entrate sfalsate, easing, sosta, zona sicura, match cut), con la misura in fotogrammi, e la applichi. Più note insieme si fanno tutte, elencate una per riga.

Se una regola di Cannas contrasta con la scheda di stile (per esempio il leggero rimbalzo in entrata), vince la scheda di stile.

## Trappole già incontrate (non rifarle)
- **Consonanti finali tagliate** (T, P, K: «sport» diventava «spor»): lo scatto arriva dopo un piccolo silenzio e il taglio sul volume lo butta via. Su ogni pezzo che finisce con quelle lettere guarda l'onda sopra 1500 Hz per 0,3 s dopo il taglio e tieni lo scatto; se è debole, alza il volume solo lì. Whisper scrive la parola intera anche quando è tagliata: non basta come controllo.
- `ffmpeg` standard non ha i filtri `ass`, `zscale`, `tonemap`, `arnndn`: usa `ffmpeg-full`. L'opzione per i grafi da file è `-/filter_complex file`, non `-filter_complex_script`.
- Con `-ss` prima di `-i` il filtro `subtitles` sbaglia i tempi: cerca dopo l'input.
- Inserti e grafiche: pts esatti con `setpts=(N+sf)/(30*TB)`, `tpad` e `trim=end_frame`. **Verifica sempre fotogramma per fotogramma** con `psnr` verso il file precedente (l'indice `n` di `psnr` parte da 1). Le sequenze PNG con trasparenza vanno prima convertite in `.mov` (`-c:v png -pix_fmt rgba`): lette direttamente perdevano fotogrammi.
- Whisper dà tempi imprecisi sul file intero (le pause finiscono dentro le parole): ritrascrivi blocco per blocco. Il testo dei blocchi può sbagliare genere e parole («stata fortunata»): confrontalo con la ritrascrizione del file finale.
- `clip-path` con testo in Chrome smette di funzionare oltre scala ~60: usa una dissolvenza a schermo pieno alla fine dell'ingresso. Scene con elementi fermi risultano «tratti fermi»: aggiungi una deriva lenta e controlla con `freezedetect`.
- Pexels rifiuta `curl` (403): leggi le pagine con il browser dell'app. Il download dal browser dell'app **non salva il file**: Davide scarica dalla pagina e lo mette in `lavoro/musica` (o in `lavoro/b-roll`). Non aggirare i blocchi.
- Non usare `rm` con asterischi: il sistema lo blocca; cancella file precisi.
- Immagine finale: **non ricodificare** quando cambia solo l'audio (`-c:v copy`) e confronta l'hash dei pacchetti video.

## Consegna
`<titolo>_completo.mp4` in `consegna`, più `testi.md`, `fonti-immagini.txt`, `effetti-sonori.md` (e `fonti-musica.txt` se c'è musica). Tieni le versioni precedenti. Di' sempre cosa hai misurato e cosa deve controllare Davide (guardare dal telefono, ascoltare in cuffia), con il secondo preciso quando qualcosa non torna.

## Pulizia a reel finito (solo dopo l'ok di Davide, mai prima)
Si cancellano per percorso preciso (senza asterischi) i file rigenerabili: i fotogrammi di `lavoro/grafiche/scene` e `gancio`, gli audio intermedi in `lavoro/audio-mix` (si tengono `voce.wav`, `sfx.wav`, il mix finale e i `.json`), i video intermedi (si tiene il video senza sottotitoli con le grafiche). `originali/` e `consegna/` non si toccano di propria iniziativa: se Davide, a reel approvato, chiede di tenere solo il file da pubblicare, si elenca cosa va via, si chiede a parte per l'originale, si mettono da parte gli script in `~/montaggio-strumenti/modelli/` e si usa il Cestino (4 dic 2026). Dire a Davide cosa è stato liberato. Prima volta: 23 nov 2026, ~684 MB liberati.

## Dopo il lavoro
Se Davide dà un'indicazione nuova di gusto, **aggiorna `memoria/wiki/stile-montaggio-reel.md`** (valore, data, perché) e una riga in `memoria/wiki/log.md`. Se scopri una trappola nuova, aggiungila qui sopra. Non rendere questa skill un posto dove salvare i gusti.
