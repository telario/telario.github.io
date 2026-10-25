# App online e ripartenza della macchina

Il sito è pubblicato con GitHub Pages su https://telario.github.io.
L’editor è un servizio separato: https://telario.antoniotrento.net.

## Percorso della richiesta

HTTPS pubblico → Cloudflare Tunnel dedicato `telario` → `http://127.0.0.1:8080` → container Docker `telario-editor-1`.

Non è richiesta autenticazione. L’app è statica e i documenti selezionati vengono elaborati nel browser: il server non riceve i progetti e i visitatori non condividono un archivio di lavoro. La cronologia resta in memoria e non esiste autosalvataggio persistente dei documenti.

## Ripartenza su Windows

- Il container ha policy Docker `unless-stopped`, conservata nella configurazione Compose dell’app.
- Docker Desktop ha `AutoStart: true` e una voce di avvio all’accesso dell’utente Windows.
- Un supervisore Cloudflare viene avviato nella stessa fase tramite la voce utente `Cloudflare Tunnel (Telario)` in `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`.
- Il supervisore è in `C:\cloudflared\start-telario-tunnel.ps1`, usa `C:\cloudflared\telario.yml`, evita duplicati e riprova dopo l’uscita del client. Il log operativo è `C:\cloudflared\telario-public.log`.
- Le credenziali del tunnel rimangono sulla macchina: non sono incluse nei repository.

Con Docker Desktop su questa installazione, il ritorno online avviene **dopo il login a Windows**, quando parte Docker. Non è un servizio di hosting attivo prima dell’accesso. Spegnimento, sospensione, connessione assente o manutenzione possono rendere l’app temporaneamente indisponibile. Il sito GitHub Pages resta indipendente.

Non è stato eseguito un riavvio completo del PC durante la configurazione. Sono stati verificati configurazione di avvio, policy Docker, riavvio del solo container e disponibilità HTTPS successiva.

## Isolamento dagli altri servizi

Telario usa un tunnel dedicato perché nel tunnel condiviso era presente un connettore con la precedente configurazione delle rotte. Il DNS del solo hostname Telario punta al tunnel dedicato. La configurazione condivisa originale è stata ripristinata byte per byte; il suo connettore non è stato arrestato.

## Controlli eseguiti

Healthcheck locale e pubblico `GET /health` → `200 ok`. Sessione anonima HTTPS senza redirect di autenticazione, demo di due pagine, modifica dei testi, download SVG/PNG, nuova scheda indipendente, nessuna richiesta di scrittura dati e nessun errore JavaScript nel percorso provato.

Il collegamento pubblico è centralizzato in `app_url` nel file `_config.yml` ed è usato da navigazione, home e pagina di avvio. L’alternativa Docker/Node locale resta disponibile in entrambe le lingue. La pubblicazione del sito è affidata al workflow GitHub Pages.
