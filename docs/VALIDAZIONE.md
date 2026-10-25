# Verifiche del sito Telario

Verifica locale del 25 ottobre 2026, build Jekyll 4.3.4 in modalità produzione.

- 24 pagine HTML generate.
- Link interni, ancore, asset, canonical, lingue, alt delle immagini e titoli controllati.
- Quattro articoli italiani e quattro inglesi, ciascuno oltre 4.000 parole.
- 48 controlli browser: tutte le pagine a 1440 × 1000 e 390 × 844.
- Nessun errore JavaScript, richiesta esterna durante il caricamento o errore HTTP.
- Nessun overflow orizzontale del documento ai due viewport.
- Menu mobile verificato con apertura, Escape e ritorno del focus al pulsante.
- Contenuto principale e navigazione mobile disponibili anche senza JavaScript.
- Reduced motion applicato a transizioni e diagramma SVG animato.
- Revisione visiva di home italiana e inglese, articolo, versione mobile e immagine social 1200 × 630.
- Footer con backlink HTML normale verso https://antoniotrento.net/, `rel="author"`, senza `nofollow`.
- Nessuna modifica ai repository `nessocrm.github.io` e `telario`.

| Articolo | Italiano | Inglese |
| --- | ---: | ---: |
| Passaggio di consegne | 4.034 | 4.635 |
| Architettura locale | 4.012 | 4.389 |
| Icone e compatibilità | 4.033 | 4.251 |
| Salvataggio | 4.030 | 4.287 |

Totale: 33.671 parole nel corpo Markdown degli articoli. Il conteggio non include il front matter. La procedura esatta è nel controllo ripetibile `scripts/check-site.py`.

I test del sito verificano contenuti e navigazione, non certificano la compatibilità dell'app .bmpr: per quella valgono i risultati e i limiti nel repository dell'app. La pubblicazione GitHub Pages richiede una verifica separata dell'esecuzione del workflow e dell'URL pubblico.
