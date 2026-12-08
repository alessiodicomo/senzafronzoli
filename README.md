# Senzafronzoli

**Toglie da interfacce e testi italiani l'aspetto «fatto con l'AI». Skill per Claude Code e gli altri agenti.**

Gradienti viola, glow, testo a gradiente, emoji al posto delle icone, MAIUSCOLETTO SPAZIATO, angoli enormi, cose che pulsano, «Bentornato, Marco! 👋» e, nei testi, «passione e professionalità a 360 gradi». Chi li vede riconosce un'interfaccia generata in fretta e si fida meno. Senzafronzoli li trova con uno script, fissa una direzione presa dal prodotto e ripulisce la schermata in sette passate.

![Prima e dopo: la dashboard di un salone passa da 46 fronzoli a 0](assets/prima-dopo.png)

[English below](#english)

## Come lavora

1. **Trova**: `fronzoli.py` legge HTML, CSS, JSX/TSX, Vue, Svelte, Astro e Markdown e riporta ogni segno con riga, estratto e correzione. Calcola l'indice di fronzoli ogni 100 righe.
2. **Decide quanto cambiare**: tutte le passate, solo i segni trovati, oppure niente se la schermata è già buona.
3. **Direzione**: quattro righe (che cos'è, carattere, mondo, il punto ricco) da approvare prima di toccare il codice.
4. **Sette passate**, in ordine: spazi, colore, icone, testi, tipografia, composizione, movimento.
5. **Verifica**: l'indice deve scendere sotto 1, e la pagina va riguardata.

L'idea di fondo: la ricchezza si sposta dalla cornice (sfondi, pulsanti, bordi) al contenuto (una foto vera, un grafico che dice qualcosa). La cornice sta zitta.

```text
$ python3 skills/senzafronzoli/scripts/fronzoli.py esempi/prima.html

**46 segni** in 30 righe · indice **153.3** ogni 100 righe (da sfrondare)

## Colore (13)
- prima.html:7 testo a gradiente → testo pieno nel colore del testo principale
- prima.html:10 bagliore colorato (glow) → profondità con un passo di superficie e un filetto sottile
...
## Testi (4)
- prima.html:16 titolo-saluto («Bentornato, Mario! 👋») → il titolo dice la pagina o il periodo
- prima.html:19 variazioni senza riferimento («+12%») → «+12% rispetto a novembre»
```

Rapporto completo: [esempi/rapporto-prima.md](esempi/rapporto-prima.md).

## Che cosa riconosce

| Gruppo | Segni |
|---|---|
| Colore | gradienti viola, indaco e fucsia; testo a gradiente; glow colorati; macchie sfocate; vetro smerigliato decorativo |
| Tipografia | maiuscolo spaziato; pesi 800-900 |
| Icone | emoji nella cornice; scintille ✨; badge «Nuovo» |
| Forma | angoli molto arrotondati ovunque |
| Movimento | pulsazioni e rimbalzi infiniti |
| Testi | saluti con la manina; esclamativi a raffica; percentuali senza riferimento; hype inglese; «non solo... ma anche»; lineette a ripetizione; 40 frasi fatte italiane con perché e alternativa ([dati/frasi.csv](skills/senzafronzoli/dati/frasi.csv)) |

Più una lista di controllo da passare a occhio ([segni.md](skills/senzafronzoli/riferimenti/segni.md)), i valori esatti per le passate ([valori.md](skills/senzafronzoli/riferimenti/valori.md)) e la guida ai testi ([testi.md](skills/senzafronzoli/riferimenti/testi.md)).

## Installazione

```bash
claude plugin marketplace add alessiodicomo/senzafronzoli
claude plugin install senzafronzoli@senzafronzoli
```

Poi apri una nuova sessione e chiedi di «togliere l'effetto AI» o di «sfrondare» una schermata. Per altri agenti copia `skills/senzafronzoli` nella cartella delle skill.

In CI, per bloccare una pagina piena di fronzoli:

```bash
python3 skills/senzafronzoli/scripts/fronzoli.py src/ --soglia 2
```

## Ringraziamenti

L'idea di togliere i segni delle interfacce generate deve molto a [unslop](https://github.com/heydamir/unslop) di Damir Sokolovsky e a [Impeccable](https://github.com/pbakaus/impeccable) di Paul Bakaus. Senzafronzoli è scritta da zero, in italiano, con uno scanner proprio e un archivio di frasi fatte della lingua italiana.

## Skill della stessa famiglia

- [bottega](https://github.com/alessiodicomo/bottega): archivio di design per i siti delle attività italiane
- [sartoria](https://github.com/alessiodicomo/sartoria): critica e rifinitura su misura di un'interfaccia
- [cruscotto](https://github.com/alessiodicomo/cruscotto): interfacce per gestionali, magazzino, ordini e dashboard

## Licenza

MIT.

---

## English

**Senzafronzoli** ("no frills") removes the AI-generated look from interfaces and Italian copy. A dependency-free scanner finds purple gradients, glows, gradient text, emoji icons, tracked uppercase labels, oversized radii, infinite pulses, wave-emoji greetings, unanchored percentages, English hype words and 40 Italian marketing clichés, then the skill sets a direction from the product and cleans the screen in seven ordered passes (spacing, colour, icons, copy, type, composition, motion). Inspired by unslop and Impeccable, written from scratch for Italian. Install with `claude plugin marketplace add alessiodicomo/senzafronzoli` and `claude plugin install senzafronzoli@senzafronzoli`.
