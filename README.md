# Telario — sito del progetto

Sito Jekyll italiano/inglese per il progetto personale [Telario](https://github.com/telario/telario), di [Antonio Trento](https://antoniotrento.net/).

## Avvio locale

Con Docker Desktop / Docker Engine e Compose v2:

```sh
docker compose up --build
```

Aprire http://localhost:4000. Per arrestare: `docker compose down`.

In alternativa, con Ruby 3.3 e Bundler:

```sh
bundle install
bundle exec jekyll serve
```

## Build e controlli

```sh
bundle exec jekyll build --strict_front_matter
python scripts/check-site.py
```

Il controllo verifica link e ancore interne, backlink autore senza nofollow, lingue, titoli, alt delle immagini, assenza dei vecchi contenuti e almeno 4.000 parole per ciascuno degli otto articoli. I contenuti sono Markdown ordinari, modificabili senza generatori o servizi esterni.

## Struttura editoriale

Home, origine personale, funzionamento, compatibilità, avvio, taccuino e privacy, ciascuno in italiano e inglese. Gli articoli trattano passaggio di consegne, architettura locale, icone aperte e salvataggio sperimentale. Le coppie linguistiche sono collegate con `alt` e `hreflang`.

Il sito descrive l'app; non ospita l'editor e non offre upload di documenti. Il codice non aggiunge analytics, cookie di profilazione, moduli o dipendenze CDN. La pagina privacy distingue sito e hosting dall'elaborazione locale dell'editor.

## Template e branding

Base: il template Jekyll locale di `nessocrm.github.io`, adattato a Telario nelle strutture di layout, navigazione, footer, SEO e articoli. I file selezionati e gli hash della base sono registrati in `docs/template-origin.json`. Il repository Nesso non viene modificato.

Identità Telario esistente: logo Wireframe, petrolio `#173D4D`, arancio `#F47847`. Il diagramma animato è SVG originale nel codice, con supporto reduced motion. La schermata dell'editor contiene soltanto la demo sintetica. Non sono presenti documenti aziendali.

## GitHub Pages

Il workflow `.github/workflows/pages.yml` compila, verifica e pubblica il sito dopo un push su `main`; le pull request eseguono solo build e controlli. In **Settings → Pages**, impostare **Source: GitHub Actions**. URL previsto: https://telario.github.io. Non è configurato un dominio personalizzato.

Il backlink autore nel footer è un normale collegamento HTML con `rel="author"`, senza `nofollow`. Le licenze dell'app e delle sue dipendenze sono descritte nel repository dell'app; la visibilità pubblica dei repository non assegna da sola una licenza generale ai contenuti del progetto.
