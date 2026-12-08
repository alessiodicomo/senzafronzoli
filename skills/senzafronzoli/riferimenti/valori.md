# Valori di riferimento

Per quando la direzione è fissata e servono numeri, non aggettivi.

## Spazi
Scala: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96. Mezzi passi da 2px solo dentro controlli piccoli.
- Righe di menù laterale: alte 32-36, 2-4 di distanza, icone 16-20 in colonna fissa.
- Card: padding 20-24; pannelli compatti 12-16.
- Bordo pagina: 16-20 su telefono, 24-32 su desktop.
- Sezioni di una landing: 64 su telefono, 96-128 su desktop.

## Neutri tinti (chiaro)
| Ruolo | Grafite (freddo) | Caldo (carta) | Inchiostro (blu) |
|---|---|---|---|
| sfondo | #F7F7F8 | #FAF7F2 | #F6F8FB |
| superficie | #FFFFFF | #FFFFFF | #FFFFFF |
| superficie-2 | #EFEFF1 | #F2EDE4 | #ECF0F6 |
| bordo | #18181B14 | #2B211814 | #0F1B2D14 |
| testo | #18181B | #2B2118 | #0F1B2D |
| testo-2 | #52525B | #5E5246 | #475569 |
| testo-3 | #71717A | #7A6E62 | #64748B |

`testo-3` solo per testo non essenziale ≥ 14px: verifica sempre il contrasto sul fondo reale.

## Neutri tinti (scuro)
sfondo #111113 · superficie #18181B · superficie-2 #222226 · bordo #FFFFFF14 · testo #EDEDEF · testo-2 #A1A1AA. Il pulsante primario può essere quasi bianco con testo scuro.

## Accento
Uno, preso dal marchio o dal mondo. Testo sopra l'accento a 4,5:1; se non ci arriva, testo scuro o accento più scuro.

## Stati (smorzati)
successo #2F7D4F · attenzione #B7791F · errore #B42318 · informazione #2563A6. Sempre con icona o testo, mai solo colore.

## Tipografia
Testo 15-17px, interlinea 1,5-1,6; titoli peso 500-600, interlinea 1,1-1,2, spaziatura −0,01/−0,02em sopra i 32px. Cifre tabellari in tabelle e prezzi.

## Forme
Raggi: 6 (controlli), 10-12 (card), 999 (pillole). Ombre: due livelli, neutre (`0 1px 2px #0000000F`, `0 8px 24px #00000014`).

## Movimento
150-200 ms per hover e focus, 200-300 ms per aperture; curva `cubic-bezier(.2,.8,.2,1)`; solo `opacity` e `transform`.
