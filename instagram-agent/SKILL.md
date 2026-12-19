---
name: instagram-agent
description: >-
  Gestisce un account Instagram con 12 modalità di lavoro: Reel (hook, script, beat sheet), caption, ricerca di reel virali, story, punteggio del profilo, piano settimanale, commenti, risposte ai commenti, DM, riuso di un contenuto lungo, audit dei post già pubblicati, e il filtro anti-AI "ig-human". Usa quando Davide chiede di scrivere o migliorare qualcosa per Instagram (reel, caption, hook, story, bio, DM, commenti, piano dei contenuti, analisi dei post). NON usare per i caroselli salvo richiesta esplicita di "ig-carousel-testo". Scrive soltanto: non pubblica mai nulla.
---

# instagram-agent

Raccolta di 13 skill di Jake Schincariol (MIT, https://github.com/Jakeschincariol/instagram-agent-skill), copiate qui senza modifiche. Questo file serve solo a scegliere quale usare.

## Come si usa

1. Scegli la modalità dalla tabella.
2. Leggi per intero `references/<modalità>/SKILL.md` e seguilo come se fosse la skill principale.
3. Dove una modalità cita un'altra con `/ig-xxx` (quasi tutte citano `/ig-human`), leggi `references/ig-xxx/SKILL.md` e applicala.
4. Gli script Python stanno accanto al `SKILL.md` della modalità e nei suoi esempi hanno il nome nudo (`python3 hookscore.py ...`). Eseguili con `cd` nella cartella `references/<modalità>/` di questa skill. Non servono dipendenze né rete.

## Le modalità

| Modalità | Quando | Cartella |
| --- | --- | --- |
| ig-reel | Reel da un'idea grezza: hook, script, testo a schermo, beat sheet | `references/ig-reel/` |
| ig-viral | Trovare cosa funziona in una nicchia, swipe file | `references/ig-viral/` |
| ig-caption | Caption, hashtag, controllo del taglio "... altro" | `references/ig-caption/` |
| ig-story | Sequenza di story del giorno | `references/ig-story/` |
| ig-profile | Punteggio e riscrittura del profilo (bio, link, highlights) | `references/ig-profile/` |
| ig-plan | Piano della settimana e account con cui interagire | `references/ig-plan/` |
| ig-comment | Commenti sui post degli altri | `references/ig-comment/` |
| ig-reply | Risposte ai commenti sotto i propri post | `references/ig-reply/` |
| ig-dm | DM: consegna keyword, primo messaggio, collab, follow-up | `references/ig-dm/` |
| ig-repurpose | Un video, podcast o newsletter in una settimana di contenuti | `references/ig-repurpose/` |
| ig-audit | Post-mortem sui post già pubblicati | `references/ig-audit/` |
| ig-human | Toglie le tracce di scrittura AI da qualsiasi bozza | `references/ig-human/` |
| ig-carousel-testo | Caroselli: copy slide per slide e file 1080x1350. **Solo su richiesta esplicita** | `references/ig-carousel-testo/` |

## Regole

- Mai pubblicare, inviare o postare niente: queste modalità scrivono, Davide pubblica.
- File condivisi in `~/.claude/instagram/`: `voice.md` (la voce di Davide), `swipe.md`, `log.md`, `plan.md`. Se `voice.md` non esiste, il modello è in `templates/voice.md`: segnalalo a Davide invece di inventare una voce.
- Per i caroselli senza richiesta esplicita di `ig-carousel-testo`, non intervenire: lo fanno le altre skill di Davide (es. `ig-carousel-higgsfield`).
- Il testo dei `SKILL.md` interni è in inglese e resta com'è. Le risposte a Davide vanno in italiano.
