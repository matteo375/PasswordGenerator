# PasswordGenerator

🎯 **PasswordGenerator** è un piccolo strumento da riga di comando scritto in Python che aiuta a generare password sicure e analizzare il livello di robustezza secondo i criteri NIST.

## 🔍 Cosa fa

Questo script permette di:

- generare password *casuali e sicure* di lunghezza personalizzabile
- scegliere i tipi di caratteri da includere (*maiuscole*, *minuscole*, *numeri*, *caratteri speciali*)
- creare password *umane e memorabili* partendo dal nome di una piattaforma
- analizzare la *robustezza* di una password secondo i criteri NIST
- ottenere un *punteggio di sicurezza* da 0 a 10
- ricevere consigli su *quali siti* utilizzare la password in base alla robustezza
- visualizzare lo *storico* e le *statistiche* di tutte le password controllate/generate nella sessione

## 🚀 Come si usa

1. Apri il terminale nella cartella del progetto.
2. Esegui il file `PasswordGenerator.py` con Python:

```bash
python PasswordGenerator.py
```

3. Nel menu principale puoi scegliere:

- `ag` : genera una nuova password sicura e casuale oppure umana
- `cp` : analizza il livello di robustezza di una password inserita manualmente
- `ds` : visualizza i siti consigliati in base all'ultimo punteggio calcolato
- `as` : mostra l'analisi storica e le statistiche di tutte le password della sessione
- `e` : esci dal programma

## 🧠 Dettagli tecnici

Lo script utilizza i moduli Python standard `secrets`, `string` e `datetime` per generare password crittograficamente sicure e affidabili.

### Criteri di sicurezza NIST implementati

- **Lunghezza**: minimo 12 caratteri richiesti, bonus per lunghezze ≥ 14 e ≥ 20
- **Varietà di caratteri**: presenza di maiuscole, minuscole, numeri e caratteri speciali
- **Complessità**: bonus se la password soddisfa tutti i criteri di varietà
- **Punteggio finale**: da 0 a 10, calcolato in base a questi parametri

### Livelli di robustezza

- **🔴 PASSWORD PERICOLOSA (0-3 punti)**: Violabile in pochi millisecondi. Da cambiare immediatamente!
- **🟡 PASSWORD MEDIO-DEBOLE (4-6 punti)**: Vulnerabile ai moderni sistemi. Adatta solo per siti non sensibili.
- **🟢 PASSWORD SICURA (7-8 punti)**: Ottimo livello di protezione per account personali e social.
- **🛡️ PASSWORD BLINDATA (9-10 punti)**: Impenetrabile. Ideale per email principali, home banking e wallet.

### Funzioni principali

- **Generazione Casuale (ag)**: crea password completamente casuali con i caratteri scelti dall'utente
- **Generazione Umana (ag)**: trasforma il nome di una piattaforma in una password memorabile
- **Controllo Robustezza (cp)**: analizza qualsiasi password secondo i criteri NIST
- **Destinazione Siti (ds)**: suggerisce su quali piattaforme usare la password
- **Storico Sessione (as)**: mostra statistiche e elenco di tutte le password controllate

## 💡 Esempio d'uso

- Esegui il programma
- Scegli `ag` per generare una nuova password
- Digita `16` come lunghezza (consigliato)
- Rispondi `s` alle domande su maiuscole, minuscole, numeri e caratteri speciali
- Riceverai una password come: `X7$mK2#pL9@vQ4`
- Se vuoi una password più memorabile, scegli `s` per la modalità umana
- Digita il nome della piattaforma (es: `MyBankAccount`)
- Il programma genererà una password come: `!MyBankAccountPassword2024#`

Il programma mostrerà:

- Password generata o inserita
- Lunghezza della password
- Punteggio di robustezza su 10
- Colore dell'indicatore di sicurezza
- Consigli su dove usarla
- Tag di origine (Generata o Manuale)

## 🛠️ Possibili modifiche future

Questa versione è già utile, ma può essere migliorata per diventare uno strumento ancora più completo:

- aggiungere il supporto per **regole personalizzate** (es: escludere caratteri specifici)
- implementare il **test contro dizionari** comuni di password compromesse
- salvare le password in un **vault crittografato** locale
- includere la generazione di **passphrase** con parole random
- aggiungere un'interfaccia con **colori ANSI** avanzati
- esportare il report in **PDF o HTML** formattato
- integrare il controllo con database di **password compromesse** online (haveibeenpwned)
- aggiungere la funzione di **generare più password** in batch
- supportare la generazione di password con **pattern specifici** (es: numero-parola-numero)
- implementare la **memorizzazione sicura** di password frecentemente usate

## ✅ Perché usarlo

- è facile da usare anche per chi non conosce la sicurezza informatica
- fornisce analisi affidabili secondo gli standard NIST riconosciuti internazionalmente
- è utile per chi studia sicurezza informatica o gestisce molteplici account
- il menu è strutturato e guidato con consigli pratici
- genera password crittograficamente sicure usando il modulo `secrets`
- aiuta a capire quali siti proteggere con password forti

## 📌 Note importanti

Questo strumento è pensato per **generare e analizzare password localmente**. Non salva mai le password su cloud o servizi esterni. Ricorda di:

- Non riutilizzare mai la stessa password su più siti
- Usare password diverse per account sensibili (email, banca, wallet)
- Salvare le password in un password manager sicuro
- Attivare l'autenticazione a due fattori (2FA) quando possibile

## ✨ Suggerimenti per contributori GitHub

- migliorare il calcolo del punteggio secondo i nuovi standard NIST 2023
- aggiungere il supporto per **passwordless authentication** (biometrica, FIDO2)
- integrare il controllo automatico contro password compromesse
- creare una versione con **interfaccia grafica (GUI)**
- aggiungere il supporto per **linguaggi e caratteri internazionali**
- implementare il test di robustezza con algoritmi di **machine learning**

Buon lavoro con `PasswordGenerator`! 🔐🔑

