## L'ambiente di lavoro

1. Un codespace è un computer Linux nel cloud con Visual Studio Code già pronto, collegato al nostro repository su GitHub. Gira sui server di GitHub e per usarlo da un altro computer non serve installare niente: bastano un browser, internet e il proprio account GitHub.

2. L'ambiente virtuale `.venv` è una cartella che contiene le librerie Python installate solo per questo progetto, tenendole separate dal resto del sistema. Non deve finire su GitHub perché pesa molto e ha tantissimi file; inoltre le librerie si reinstallano facilmente usando `requirements.txt`.

3. Con **Commit** salviamo una fotografia delle modifiche fatte ai file dentro il codespace, aggiungendo un messaggio di descrizione. Con **Sync Changes**, invece, inviamo davvero quei salvataggi online su GitHub per metterli al sicuro.


## Il primo server: ping-pong
1. Nel Passo 2 esisteva solo la rotta `/ping`, quindi aprendo l'indirizzo principale `/` il server non trovava nulla e rispondeva con errore 404. Nel Passo 7 abbiamo collegato la cartella `static` e aggiunto la rotta `@app.get("/")` che mostra la pagina `index.html`.

2. Nella richiesta `GET /gioca?parola=ping` la parola viene scritta direttamente nell'indirizzo URL ed è visibile a tutti. Nella richiesta `POST /gioca`, invece, la parola viaggia nascosta nel corpo della richiesta in formato JSON.

3. La classe `Colpo` serve a descrivere la forma esatta dei dati JSON che il server si aspetta di ricevere nella richiesta POST (cioè un campo `parola` di tipo testo). Se nel JSON manca il campo `parola`, FastAPI blocca la richiesta e risponde con il codice di errore 422.

4. Nei servizi reali una rotta come `/ping` serve a controllare in modo veloce che il server sia acceso, raggiungibile e funzionante, senza fargli fare operazioni pesanti.