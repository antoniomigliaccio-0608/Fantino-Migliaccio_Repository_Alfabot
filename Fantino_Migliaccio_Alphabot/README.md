# Fantino_Migliaccio_Alphabot

Raccolta dei 5 esercizi AlphaBot descritti nel PDF del progetto
(Emanuele Fantino, Antonio Migliaccio – 5ª BROB).

| Cartella | Esercizio | Funzionamento |
|---|---|---|
| `01_Avanti_Per_5_Secondi` | es1 | Il robot va avanti per 5 secondi e poi si ferma. |
| `02_Percorso_Quadrato` | es2 | Ripete 4 volte "avanti 1 s + curva a destra 0,4 s" disegnando un quadrato. |
| `03_Comandi_Da_Tastiera` | es3 | Legge da terminale i comandi (avanti, indietro, destra, sinistra, esci) ed esegue il movimento per 1 secondo. |
| `04_Controllo_Remoto_TCP_Con_Login` | es4 | Server TCP sul Raspberry e client sul PC: login su `autenticazione.db`, guida con W/A/S/D, stop con spazio, velocità con le frecce. |
| `05_Guida_WASD_Velocita_Sensori` | versione finale | Client con `pynput` (premo = movimento, rilascio = stop), velocità con `+`/`-` e sensori a infrarossi che bloccano l'avanzata davanti a un ostacolo. |

## Note di esecuzione

- Gli esercizi 01–03 vanno eseguiti sul Raspberry Pi con la libreria `RPi.GPIO`.
- L'esercizio 04 richiede `autenticazione.db` nella stessa cartella del client e l'IP del Raspberry impostato in `client.py` (`SERVER_IP`).
- L'esercizio 05 richiede `pynput` sul PC del client e l'IP del Raspberry impostato in `client.py` (`SERVER_ADRS`).
