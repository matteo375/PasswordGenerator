# 🔐 PasswordGenerator

🎯 **PasswordGenerator** è un potente e dinamico strumento da riga di comando (CLI) scritto in Python, progettato per la generazione casuale e sicura di chiavi crittografiche, l'umanizzazione delle password e l'analisi della robustezza basata sui criteri NIST.

## 🔍 Cosa fa

Questo script permette di:
* **Generare chiavi casuali ad alta entropia** configurando la lunghezza e i set di caratteri desiderati.
* **Umanizzare le password generate** associandole in modo intelligente al nome di una piattaforma web.
* **Applicare un padding dinamico e imprevedibile** tramite l'estrazione casuale e crittograficamente sicura di tag di sicurezza.
* **Analizzare e stimare il punteggio di robustezza (0-10)** di qualsiasi password rispetto ai criteri di vulnerabilità NIST.
* **Calcolare la compatibilità d'uso sui siti web** in base al livello di sicurezza calcolato.
* **Mostrare un riepilogo statistico e lo storico completo** di tutte le password esaminate nella sessione corrente.

## 🚀 Come si usa

1. Apri il terminale nella cartella del progetto.
2. Esegui il file `PasswordGenerator.py` con Python:
   ```bash
   python PasswordGenerator.py
Nel menu principale puoi scegliere:

ag : Avvia/Riavvia il sistema di generazione. Configura la lunghezza (minimo 12 caratteri) e decidi tramite domande di integrità se includere Maiuscole, minuscole, numeri e caratteri speciali. Successivamente, puoi scegliere se mantenere la chiave casuale o renderla più "Umana".

cp : Analisi e controllo robustezza password. Inserisci una password già nota per calcolarne il punteggio NIST. Il tool riconoscerà automaticamente se la password è stata generata dal sistema o inserita manualmente.

ds : Calcolo dei siti web concessi. Mostra un report dettagliato sui siti in cui l'ultima password analizzata può essere considerata efficace (es. Home Banking vs Forum pubblici).

as : Visualizza l'analisi storica. Mostra il totale delle chiavi esaminate, la media matematica della robustezza della sessione e l'elenco completo in memoria con i relativi tag d'origine.

e  : Esci dal programma. Arresta in modo sicuro tutti i sistemi e chiude la CLI.

🧠 Dettagli tecnici
Lo script è sviluppato interamente con librerie standard di Python e non necessita di installazioni esterne tramite pip.

Sicurezza e Casualità
A differenza delle funzioni pseudo-casuali deterministiche, questo tool implementa esclusivamente il modulo secrets. Questo garantisce che ogni carattere estratto e ogni tag aggiuntivo scelti provengano da generatori di numeri casuali crittograficamente sicuri (CSPRNG) gestiti direttamente dal sistema operativo.

Calcoli e Algoritmi supportati
Analisi dei Set: Controllo iterativo sulla presenza di stringhe ASCII Uppercase, Lowercase, Digits e Punctuation.

Algoritmo di Scoring NIST: Calcolo della robustezza basato sulla lunghezza complessiva e sulla varietà dei set utilizzati, con bonus matematici per chiavi ad alto fattore di sicurezza.

Umanizzazione e Controllo Vulnerabilità: Se l'utente inserisce un nome piattaforma inferiore a 12 caratteri, il sistema offre un ciclo di sicurezza interattivo per forzarne il reinserimento o applicare l'allungamento automatico avanzato.

💡 Esempio d'uso
Inserisci ag nel menu principale.

Imposta una lunghezza (es. 14) e rispondi s a tutte le domande di integrità.

Il sistema genera la password casuale e chiede se desideri renderla più Umana. Digita s.

Digita il nome di una piattaforma corta, ad esempio Sky.

Il sistema rileva la vulnerabilità (< 12 caratteri) e chiede come procedere. Digita n per automatizzare il processo.

Il programma mostrerà la password d'élite finale generata, che combinerà simboli, la capitalizzazione della piattaforma, l'anno corrente e un tag crittografico imprevedibile pescato dalla memoria (es. ?SkyDigitalId2026!).

🛠️ Possibili modifiche future
Questa versione è già estremamente stabile, ma può essere espansa per diventare ancora più completa:

Salvare lo storico completo delle password su un file locale cifrato .txt o .csv prima dell'uscita.

Integrare il modulo nativo getpass nel menu cp per mascherare l'input della password durante la digitazione sul terminale.

Integrare una chiamata API protetta (es. Have I Been Pwned) tramite la libreria requests per verificare se la password inserita manualmente dall'utente ha subito un data breach pubblico in passato.

Creare un set di funzioni riutilizzabili all'interno di un pacchetto separato per consentire l'importazione del generatore in altri software.

✅ Perché usarlo
Utilizza algoritmi crittografici reali e sicuri al 100% (secrets).

Offre un'interfaccia a riga di comando pulita, curata graficamente in ASCII Art e ricca di emoji intuitive.

Risolve il problema delle password difficili da ricordare offrendo un'alternativa "Umana" ma comunque blindata.

Ottimo strumento didattico per comprendere le linee guida del NIST sulla sicurezza delle credenziali.

📌 Nota importante
Questo strumento è pensato per scopi di sicurezza personale e audit delle proprie password. Le password generate o analizzate vengono mantenute esclusivamente all'interno della memoria RAM della sessione corrente dello script e non vengono inviate a nessun server esterno.

✨ Suggerimenti per contributori GitHub
Espandere la lista tagAggiuntivi con nuovi pattern linguistici per aumentare l'entropia complessiva delle chiavi umanizzate.

Ottimizzare i cicli for di verifica dei caratteri del sistema NIST per ridurne la complessità computazionale.

Introdurre un sistema di localizzazione multilingua per i log e i messaggi mostrati all'utente sul terminale.

Buon lavoro con PasswordGenerator! 🔐🛡️
