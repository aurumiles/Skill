---
name: copione-parlato
description: SKILL COPIONE PARLATO — Scrive e rivede copioni, ganci, chiusure e caption dei reel di @aurumiles nella voce di Davide (profonda, epica, che spiega, con le sue parole tecniche come «integro» e «cammino»), in italiano parlato che direbbe a un amico, e con dentro un piccolo passo pratico che fa salvare e condividere il reel. Usala ogni volta che si scrive o si rielabora un copione di reel, e dopo ogni reel per aggiornarsi. Si affina a ogni reel: vedi la sezione «Dopo ogni reel».
---

# Copione parlato

Obiettivo di Davide (29 nov 2026): testi **suoi**, parlati, che la gente **salva e condivide** perché «ha senso», anche chi non fa boxe. Questa skill **non è finita**: ogni reel la migliora. Le cose che cambiano stanno in due pagine del wiki, non in questo file:

- `memoria/wiki/voce-di-davide.md` — tono, le sue parole, le parole da evitare (le legge uno script)
- `memoria/wiki/copione-parlato-diario.md` — regole imparate e cosa è cambiato reel per reel

## Prima di scrivere
1. Leggi `identity.md`, poi lancia **`python3 script/fonti_copione_parlato.py`** e leggi l'output. Non copia niente: allinea il wiki con la memoria di Claude (rilancia la migrazione se una memoria è più nuova), poi stampa le regole di Davide (le memorie sul vocabolario, il registro, la firma, la struttura delle caption, il romanesco, il funnel, il profilo, il ritmo di 146 parole al minuto…), la pagina `voce-di-davide`, le **Regole imparate** del diario, le fratture del video e i suoi concetti del Metodo (le sue parole tecniche). **Così la skill è sempre aggiornata con la memoria**: quando una memoria cambia, cambia anche quello che leggi. Una memoria nuova entra da sola se contiene il collegamento `[[voce-di-davide]]`; altrimenti si aggiunge all'elenco `MEMORIE` dello script. Non reinventare regole.
2. Se è un reel già impostato, leggi `copione_*.txt` e `caption_*.txt` della cartella. Se il reel è già girato, parti da quello che si sente davvero nel video, non dal testo scritto.
3. **Etichetta in testa: FUNNEL e TIPO.**
   - Funnel: TOFU 60% (crescita, universale), MOFU 30% (fidelizzare), BOFU 10% (autorevolezza e vendita). Lo decide **cosa dici**, non il formato. Test TOFU: lo ascolterebbe anche chi non fa boxe?
   - Tipo (uno dei quattro): situazionale · micro-problema · check-list/tutorial · impersonificazione. Dettaglio in `memoria/wiki/contenuti-funnel.md`. Non è obbligato a essere TOFU, ma deve far dire «ha senso». I reel sull'integrità con il prezzo pagato sono MOFU/BOFU (l'integrità è «il risultato che si compra»).

## L'arco di Davide: dal problema al prezzo che compra l'integrità
Come Davide vuole far evolvere un tema (29 nov 2026), nei reel **MOFU e BOFU** sul filo dell'integrità. I passi sono cinque, nell'ordine:
1. **Il problema.** Parte da una situazione che il pubblico vive (invidia, scuse, paura, fretta), detta in «tu». Lo dice il gancio.
2. **Il ring.** Lì quel problema non ha spazio, e si spiega perché (sul ring ti vedi davvero, non hai nessuno da guardare né da incolpare).
3. **Il prezzo, che si vede.** Questo sport ti fa pagare, ed è evidente: il volto che si deforma, i segni sul corpo. È la prova concreta, non un'affermazione.
4. **Con quel prezzo compri l'integrità.** Ti rende intero (una persona sola); il problema del punto 1 non ti appartiene più. Poi «non è arroganza».
5. **Un passo** per chi è ancora dentro il problema (si può mettere sul cartello finale).
Nei **TOFU** basta il punto 1 con una scoperta (senza il prezzo). Paletti: il prezzo è **un fatto, non un invito a farsi male** (niente «no pain no gain», vedi il paletto in `cammino-guerriero.md`); serve un ancoraggio più duro del solito; detto in «tu», senza dettagli clinici e senza fatti su Davide che non stanno in `scheda-davide-per-le-lezioni.md`. Il cuore di tutto: **il sacrificio è il modo in cui si compra l'integrità**.

## Come si scrive
1. **Parti dal problema** (punto 1 dell'arco): un solo bisogno, una sola frase che lo dice. Il gancio parla di chi guarda, si capisce senza audio, dura meno di 5-10 secondi.
2. **La spiegazione prima dell'effetto.** Ogni passaggio risponde a «perché?». Se un legame tra due frasi non si capisce (come «il ring non lascia questo spazio» senza dire quale), si scrive il pezzo mancante.
3. **Il passo pratico (obbligatorio).** Il reel lascia **una cosa da fare in meno di dieci secondi**, nella forma «quando succede X, fai Y», che è il se-allora di Davide. È il pezzo che fa salvare («me lo rivedo») e condividere («lo mando a lui»). Deve risolvere la situazione del reel, non solo dire «non devi più…». Costruiscilo con i suoi strumenti (le prove, il lunedì, il minimo, nome-segnale-azione). Una promessa («ti aiuto a…») non vale: il passo sta dentro il video.
4. **Tono:** profondo, epico, che spiega. Fatto concreto → spiegazione → una frase alta per punto-chiave. Impersonale e senza vanto. Volume secondo il pilastro (vedi `voce-di-davide.md` §1).
5. **Il test dell'amico**, frase per frase: «lo direi a un amico, così?» Una idea per frase. Parole sue dove esistono (§3 della pagina voce). Mai spiegare con un sinonimo una parola che è già sua.
6. **Fatti su Davide solo da fonte** (`scheda-davide-per-le-lezioni.md`, `identity.md`). Altrimenti `[DA DAVIDE]` e si chiede, mai inventare.
7. **Durata: 30 secondi, mai fuori da 15-45** (Davide, 29 nov 2026). A 146 parole al minuto sono ~75 parole per 30 secondi, 110 al massimo. Le parole da dire sono gancio + struttura; la CTA e il passo pratico possono stare a schermo (cartello finale) e in caption senza pesare sulla voce. Si controlla con `python3 script/controlla_parole_copione.py --durata "<cartella>"`. **Prima di tagliare mostra a Davide la versione intera con le parole contate per blocco e decidete insieme; non accorciare da solo. Si taglia l'astratto, mai il dato reale** (il naso, i segni sul corpo, il prezzo pagato): senza il dato non c'è sostanza. Ogni frase accorciata deve restare chiara e completa da sola. Se sfora si taglia senza perdere la sua struttura; quello che si toglie dalla voce va in caption e si scrive nel riquadro NON DA DIRE.

## La chiusura
È un **controllo**, non un testo: a chi parlo, una prova, un motivo per agire adesso, cosa faccio. Le risposte stanno già nel testo (a chi parlo nel gancio, la prova nel fatto, il motivo e il passo nel finale). **Non si scrivono mai come etichette da dire.** Nel copione le quattro righe vanno nel riquadro `NON DA DIRE:`. «Segui il metodo» sta nella firma della caption.

## Prima di consegnare
1. `python3 script/controlla_parole_copione.py --durata "<cartella del reel>"` → niente nella lista «Da evitare» (le «Da valutare» si guardano a occhio) e durata tra 15 e 45 secondi.
2. Passa il testo dalla lista in `memoria/wiki/fratture-del-video.md`.
3. Copione e caption dicono le stesse cose. Caption: struttura e firma da `caption-reel.md` e `firma-caption-reel`; hashtag al massimo 5.
4. Scrivi `copione_<titolo>.txt` con le intestazioni GANCIO / PRIMA IMMAGINE / STRUTTURA / FINALE / CALL TO ACTION / NON DA DIRE / NOTA. Poi `python3 script/copione_reel_pdf.py "<cartella>" --force` e guarda il PDF. La caption resta solo txt.
5. **Bozze sì, invii no:** niente si pubblica senza che Davide l'abbia letto.
6. Se ti viene in mente una parola che Davide potrebbe non dire, **chiedigliela** a fine reel («c'è una parola che tu non diresti?»).

## Dopo ogni reel (non si salta)
Appena Davide approva o corregge un copione, **prima di passare al reel dopo**:
1. Scrivi in `copione-parlato-diario.md` una voce con la data, il titolo del reel, funnel e tipo, **cosa è cambiato** e **perché**, quali parole ha segnalato.
2. Se è nata una regola che vale sempre, aggiungila a «Regole imparate» del diario.
3. Parole nuove sue → `voce-di-davide.md` §3. Parole che ha bocciato → §4 «Da evitare» (la riga col `→` che lo script legge). Parole che ho solo dubitato → «Da valutare».
4. Se questo file `SKILL.md` ha un passaggio che non ha funzionato, **correggilo qui** e annotalo nel diario. Se ripeti a mano lo stesso controllo tre volte, scrivi uno script.
5. Una riga in cima a `memoria/wiki/log.md`, e rilancia `python3 script/migra_memorie_claude.py` se hai toccato la memoria. **Tutto finisce su GitHub** (anche questa skill, gli script e le pagine): lo fa da solo `script/sync_automatico.sh` ogni 10 minuti; se Davide ha detto di caricare subito, lancialo a mano e controlla che `git status -sb` non dica «ahead».
6. Ogni 5 reel: rileggi tutto il diario e proponi a Davide una potatura (regole che non servono più, cose da unire).

## Cosa non fa
Non decide il calendario, non pubblica, non cambia le lezioni già registrate. Se Davide vuole togliere una parola anche dalle lezioni (esempio «regge» nei concetti del Metodo), si chiede prima.
