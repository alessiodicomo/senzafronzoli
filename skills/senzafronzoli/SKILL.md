---
name: senzafronzoli
description: "Toglie da interfacce e testi l'aspetto «fatto con l'AI»: gradienti viola, glow, testo a gradiente, emoji come icone, maiuscoletto spaziato, angoli enormi, elementi che pulsano, saluti con la manina, frasi fatte italiane («passione e professionalità», «a 360 gradi», «soluzioni innovative»). Trova i segni con uno script, fissa una direzione presa dal prodotto e ripulisce la schermata in sette passate. Usala quando l'utente chiede di «sistemare», «rendere più professionale», «togliere l'effetto AI» o «sfrondare» una pagina, una landing, una dashboard o un'app generata con un assistente, in qualunque framework."
license: MIT
metadata:
  author: Alessio Di Como
  version: "1.0.0"
---

# Senzafronzoli

Le interfacce generate in fretta sbagliano tutte allo stesso modo: ogni superficie brilla, ogni etichetta ha la sua emoji, gli spazi sono quelli che il modello ha scritto quel giorno, i testi promettono «eccellenza» e «passione». Il risultato è riconoscibile a colpo d'occhio, e chi lo riconosce si fida meno.

Togliere i fronzoli non vuol dire rendere tutto grigio. Vuol dire **spostare la ricchezza**: dalla cornice (sfondi, pulsanti, bordi, etichette) al contenuto (una foto vera, un grafico che dice qualcosa, il prodotto stesso). La cornice sta zitta, il contenuto parla.

## Procedura

### 1. Trova
```bash
python3 scripts/fronzoli.py <cartella-o-file>
```
`scripts/` è nella cartella di questa skill. Il rapporto raggruppa i segni per colore, tipografia, icone, forma, movimento e testi, con riga, estratto e correzione. L'**indice** è il numero di segni ogni 100 righe: sopra 3 la schermata va sfrondata.

Poi guarda la pagina renderizzata (390px e 1440px). Lo script vede il codice, non l'impressione d'insieme: aggiungi al rapporto quello che vedi tu, usando [riferimenti/segni.md](riferimenti/segni.md) come lista di controllo.

### 2. Decidi quanto cambiare
- **Molti segni in più gruppi**: tutte le passate.
- **Pochi segni** in una schermata già progettata: solo quelli, senza toccare palette, layout e testi buoni. Le idee più grandi vanno nel rapporto come proposte.
- **Nessun segno**: dillo e proponi al massimo tre ritocchi con valori precisi. Non cambiare una schermata buona per farla diversa.

### 3. Direzione
Prima di toccare il codice scrivi quattro righe, ricavate da che cosa fa il prodotto e per chi, mai dalle mode:
- **Che cos'è**: una frase semplice. «Gestionale per le prenotazioni di un barbiere.»
- **Carattere**: tre parole concrete. Vietate «moderno, pulito, elegante, innovativo»: descrivono qualunque cosa.
- **Mondo**: il luogo o il materiale da cui viene. Un barbiere: specchi, legno scuro, la poltrona, il pettine. Da qui vengono la tinta dei neutri, l'accento, le immagini.
- **Il punto ricco**: dove la schermata si concede colore e dettaglio (una sola cosa).

Mostra rapporto e direzione all'utente e aspetta l'ok prima di modificare, a meno che non abbia già detto di procedere.

### 4. Sette passate, in ordine
Finisci ogni passata su tutta la schermata prima della successiva. Valori esatti in [riferimenti/valori.md](riferimenti/valori.md).

1. **Spazi**: griglia di 4px, stessa cosa stessa misura, gruppi evidenti. Prima di tutto, perché cambia come si legge il resto.
2. **Colore**: una scala di neutri tinta verso il mondo, tre ruoli per il testo, un accento usato poco. Via gradienti di tinta, testo a gradiente, glow, ombre colorate, macchie sfocate, bordi neon.
3. **Icone**: un solo set a linea, una misura, un colore. Via le emoji dalla cornice, via le scintille ✨.
4. **Testi**: titoli che dicono che cosa c'è, pulsanti verbo + oggetto, numeri con il loro riferimento, italiano curato. Vedi [riferimenti/testi.md](riferimenti/testi.md).
5. **Tipografia**: pesi 400-600, frase normale invece del maiuscolo spaziato, cifre tabellari, al massimo due famiglie.
6. **Composizione**: allineamenti a pochi assi, una cosa dominante, il punto ricco al suo posto.
7. **Movimento**: niente che pulsa o rimbalza da solo; transizioni brevi in risposta a un'azione; `prefers-reduced-motion` rispettato.

### 5. Verifica e rapporto
Rilancia `fronzoli.py`: l'indice deve scendere sotto 1. Riguarda la pagina. Poi riferisci: la direzione, che cosa è cambiato in ogni passata (poche righe), che cosa resta da decidere (foto vere, dati, marchio).

## Regole
- **Il prodotto resta**: funzioni, contenuti e ordine delle sezioni non cambiano senza chiedere.
- **Il marchio vero resta**: un logo, un colore o un carattere del cliente si tengono. Un gradiente viola-blu con scintille non è un marchio, anche se è nel logo, a meno che l'utente non dica il contrario.
- **Dati veri**: togliere «leader nel settore» non autorizza a scrivere «30 anni di esperienza» se nessuno l'ha detto. Usa `[DA CONFERMARE]`.
- **Una cosa ricca per schermata.**
