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

Il sito descrive l’app e collega la prova pubblica senza login su https://telario.antoniotrento.net, configurata in `app_url`. L’editor è servito separatamente tramite Cloudflare Tunnel; GitHub Pages serve soltanto il sito. Nessuna delle due pagine offre un servizio di upload dei documenti: il contenuto selezionato viene elaborato nel browser. Il codice non aggiunge analytics, cookie di profilazione, moduli o dipendenze CDN. La pagina privacy distingue sito e hosting dall'elaborazione locale dell'editor.

## Temi e copertine

Il selettore chiaro/scuro è presente su tutte le pagine, anche nella scelta lingua iniziale. Usa la preferenza di sistema al primo accesso e conserva la scelta esplicita nel localStorage, con la chiave `theme` già usata dal template Nesso. Lo script iniziale applica il tema prima dei CSS. Il comando resta disponibile con storage bloccato.

Quattro copertine editoriali originali sono condivise dalle coppie linguistiche: passaggio di consegne, architettura locale, icone e salvataggio. I file sono in `assets/images/blog/`, WebP a 1600 e 800 pixel; i testi alternativi sono localizzati nel front matter. Gli articoli usano la propria copertina anche nei metadati Open Graph e Twitter. Metodo e prompt completi: `docs/blog-cover-prompts.json` (strumento integrato image_gen).

## Template e branding

Base: il template Jekyll locale di `nessocrm.github.io`, adattato a Telario nelle strutture di layout, navigazione, footer, SEO e articoli. I file selezionati e gli hash della base sono registrati in `docs/template-origin.json`. Il repository Nesso non viene modificato.

Identità Telario esistente: logo Wireframe, petrolio `#173D4D`, arancio `#F47847`. Il diagramma animato è SVG originale nel codice, con supporto reduced motion. La schermata dell'editor contiene soltanto la demo sintetica. Non sono presenti documenti aziendali.

## GitHub Pages

Il workflow `.github/workflows/pages.yml` compila, verifica e pubblica il sito dopo un push su `main`; le pull request eseguono solo build e controlli. In **Settings → Pages**, impostare **Source: GitHub Actions**. URL previsto: https://telario.github.io. Non è configurato un dominio personalizzato.

Il backlink autore nel footer è un normale collegamento HTML con `rel="author"`, senza `nofollow`. Le licenze dell'app e delle sue dipendenze sono descritte nel repository dell'app; la visibilità pubblica dei repository non assegna da sola una licenza generale ai contenuti del progetto.
