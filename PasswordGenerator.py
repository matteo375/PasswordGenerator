import secrets
import string
import datetime
import sys

lettereAlfabetoMaiuscole = string.ascii_uppercase
lettereAlfabetoMinuscole = string.ascii_lowercase
valoriNumerici = string.digits
tuttiCaratteriSpeciali = string.punctuation

ultimoPunteggioCalcolato = -1

tagAggiuntivi = [
    "Password", "SecretPwd", "OnlinePassword", "SecurePassword", "PwdSecure",
    
    # --- (Tech & Web) ---
    "NetAccess", "WebKey", "CloudPass", "UserKey", "WebAuth", 
    "DigitalId", "AppAccess", "NetCode", "PortalKey", "SitePass",
    
    # --- (Security & Shield) ---
    "SafeCode", "CryptKey", "GuardPwd", "ShieldPass", "LockKey", 
    "VaultCode", "PrivateKey", "ArmorPass", "CyberKey", "DataGuard",
    
    # --- (Varianti e Abbreviazioni Umane) ---
    "PassCode", "SecretKey", "MainPass", "EntryCode", "SafePass", 
    "MasterKey", "UserPwd", "CryptPass", "AccessKey", "PrivKey"
]
storicoPasswordGenerate = []
storicoPassword = []

print(r"""
██████╗ ██╗    ██╗██████╗  ██████╗ ███████╗███╗   ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗ 
██╔══██╗██║    ██║██╔══██╗██╔════╝ ██╔════╝████╗  ██║██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗
██████╔╝██║ █╗ ██║██║  ██║██║  ███╗█████╗  ██╔██╗ ██║█████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝
██╔═══╝ ██║███╗██║██║  ██║██║   ██║██╔══╝  ██║╚██╗██║██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗
██║     ╚███╔███╔╝██████╔╝╚██████╔╝███████╗██║ ╚████║███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║
╚═╝      ╚══╝╚══╝ ╚═════╝  ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝
""")

print("\n---------- AVVIO TUTTI I SISTEMI E MOSTRO L'OBBIETTIVO DEL TOOL... ----------")
print(r"""ℹ️ INFO: Utente benvenuto nel nostro programma, qui calcoleremo: 
    • la generazione casuale e sicura di chiavi crittografiche,
    • l'analisi e il controllo della robustezza secondo i criteri NIST,
    • la compatibilità e la destinazione d'uso sui siti web,
    • il riepilogo statistico e lo storico completo della sessione.
(su una password che genererai o inserirai manualmente).""")
print("-----------------------------------------------------------------------------")

while True:
    print("\n---------- CARICAMENTO MENU PRINCIPALE... ----------")
    print(r"""1. ag  /  ▶️ Avvia/Riavvia il sistema di generazione
2. cp  /  🔍 Analisi e controllo robustezza password
3. ds  /  🌐 Calcolo dei siti dove la tua password può essere efficace
4. as  /  📝 Visualizza l'analisi storica delle tue password e riguarda i punteggi
5. e   /  ❌ Esci dal programma""")
    print("----------------------------------------------------")

    sceltaMenu = input("> Benvenuto utente inserisci un'opzione elencata quì sopra: ").lower()

    if sceltaMenu == "ag":
        caratteriScelti = ""
        passwordSalvata = ""
        domandeSaltate = []
        counterDomandaSaltata = 0

        while True:
            print("\n---------- AVVIANDO IL SISTEMA DI GENERAZIONE (ag)... ----------")
            try:
                lunghezzaPassword = int(input("> Utente inserisci la lunghezza per generare la password SICURA min. 12 (consigliato: 16+ CARATTERI): "))
                if lunghezzaPassword < 12:
                    print("⚠️ ATTENZIONE: Utente una password inferiore a 12 caratteri non è sicura, Inserisci un valore più alto.")
                    continue
                else:
                    break
            except ValueError:
                print("❌ ERROR: Utente devi inserire un numero intero valido! Riprova...")
        print("\n---------- MOSTRO DOMANDE DI INTEGRITÀ PER CALIBRARE IL SISTEMA... ----------")
        while True:
            lettereMaiuscole = input("> Utente ora ti chiediamo di decidere se la password deve includere lettere MAIUSCOLE (s / n): ").lower()
            if lettereMaiuscole == "s":
                caratteriScelti += lettereAlfabetoMaiuscole
                break
            elif lettereMaiuscole == "n":
                print("⏩ SALTATO: (Lettere Maiuscole).")
                domandeSaltate.append("Lettere Maiuscole")
                counterDomandaSaltata += 1
                break
            else:
                print("❌ ERROR: Inserimento sconosciuto ti ricordiamo utente che esistono solo 2 opzioni (s / n).")
                continue

        while True:
            lettereMinuscole = input("> Utente invece ora ti chiediamo di decidere se la password deve includere lettere minuscole (s / n): ").lower()
            if lettereMinuscole == "s":
                caratteriScelti += lettereAlfabetoMinuscole
                break
            elif lettereMinuscole == "n":
                print("⏩ SALTATO: (Lettere Minuscole).")
                domandeSaltate.append("Lettere Minuscole")
                counterDomandaSaltata += 1
                break
            else:
                print("❌ ERROR: Inserimento sconosciuto ti ricordiamo utente che esistono solo 2 opzioni (s / n).")
                continue

        while True:
            simboliNumerici = input("> Utente ora ti chiediamo invece di decidere se la password deve includere simboli numerici [1, 2, 3...] (s / n): ").lower()
            if simboliNumerici == "s":
                caratteriScelti += valoriNumerici
                break
            elif simboliNumerici == "n":
                print("⏩ SALTATO: (Simboli Numerici).")
                domandeSaltate.append("Simboli Numerici")
                counterDomandaSaltata += 1
                break
            else:
                print("❌ ERROR: Inserimento sconosciuto ti ricordiamo utente che esistono solo 2 opzioni (s / n).")
                continue

        while True:
            caratteriSpeciali = input("> Utente ora per ultimo ti chiediamo di decidere se la password deve includere caratteri speciali [!@#$%^&*...] (s / n): ").lower()
            if caratteriSpeciali == "s":
                caratteriScelti += tuttiCaratteriSpeciali
                break
            elif caratteriSpeciali == "n":
                print("⏩ SALTATO: (Caratteri Speciali).")
                domandeSaltate.append("Caratteri Speciali")
                counterDomandaSaltata += 1
                break
            else:
                print("❌ ERROR: Inserimento sconosciuto ti ricordiamo utente che esistono solo 2 opzioni (s / n).")
                continue

        if not caratteriScelti:
            print("⚠️ ATTENZIONE: Utente non è possibile generare una password senza dei criteri di generazione ci dispiace.")
            continue

        for i in range(lunghezzaPassword):
            pescatore = secrets.choice(caratteriScelti)
            passwordSalvata += pescatore
        
        print("\n--------------------  🔐  --------------------")
        print(f"🔐 ➔ 🔑 SUCCESS:: Password generata con SUCCESSO: {passwordSalvata} 🔑")
        print("----------------------------------------------")

        print("\n---------- AVVIANDO IL SISTEMA DI UMANIZZAZZIONE PASSWORD E ATTENDO INPUT... ----------")
        richiestaPasswordUmana = input("> Utente ti ricordiamo che tutte le password generate sono casuali e difficili da ricordare... desideri una password più UMANA? (s / n): ").lower()
        if richiestaPasswordUmana == "s":
            passwordSalvata = ""
            while True:
                print("\n---------- CARICANDO IL SISTEMA DI INPUT PIATTAFORMA E CALIBRANDO IL SISTEMA DI GENERAZIONE (UMANA)... ----------")
                nomeDestinazionePassword = input("> Ok utente ora ti chiediamo di inserire il nome della piattaforma su cui vorresti inserire questa password (min. 12 caratteri): ")
                if len(nomeDestinazionePassword) < 12:
                    print(f"ℹ️ INFO: Utente il nome della piattaforma per la creazione della password è minore di 12 caratteri: {len(nomeDestinazionePassword)}")
                    richiestaAllungamento = input("⚠️ ATTENZIONE: Utente sei sotto i 12 caratteri, sei vulnerabile inserisci una password più lunga o dovremmo allungarla noi, digita (s) per allungarla oppure (n) per automatizzare il processo: ").lower()
                    if richiestaAllungamento == "n":
                        pescatoreCarattere = secrets.choice(tuttiCaratteriSpeciali)
                        formattazionePassword = nomeDestinazionePassword.capitalize()
                        dataAnno = datetime.datetime.now().year
                        randomTag = secrets.choice(tagAggiuntivi)
                        passwordSalvata = pescatoreCarattere + formattazionePassword + randomTag + str(dataAnno) + secrets.choice(tuttiCaratteriSpeciali) # Con str() facciamo diventare quello che era un'intero una stringa.
                        break
                    elif richiestaAllungamento == "s":
                        continue
                else:
                    pescatoreCarattere = secrets.choice(tuttiCaratteriSpeciali)
                    formattazionePassword = nomeDestinazionePassword.capitalize()
                    dataAnno = datetime.datetime.now().year
                    passwordSalvata = pescatoreCarattere + formattazionePassword + str(dataAnno) + secrets.choice(tuttiCaratteriSpeciali) # Con str() facciamo diventare quello che era un'intero una stringa.
                    break
        
        punteggioRobustezza = 0

        if len(passwordSalvata) >= 20:
            punteggioRobustezza += 4
        elif len(passwordSalvata) >= 14:
            punteggioRobustezza += 2
        elif len(passwordSalvata) < 12:
            print("⚠️ ATTENZIONE: Sotto i 12 caratteri sei vulnerabile, ti consigliamo assolutamente il cambio password.")

        for carattere in passwordSalvata:
            if carattere in lettereAlfabetoMaiuscole:
                punteggioRobustezza += 1
                break
        for carattere in passwordSalvata:
            if carattere in lettereAlfabetoMinuscole:
                punteggioRobustezza += 1
                break
        for carattere in passwordSalvata:
            if carattere in valoriNumerici:
                punteggioRobustezza += 1
                break
        for carattere in passwordSalvata:
            if carattere in tuttiCaratteriSpeciali:
                punteggioRobustezza += 1
                break

        if len(passwordSalvata) >= 12 and punteggioRobustezza >= 4:
            punteggioRobustezza += 2

        ultimoPunteggioCalcolato = punteggioRobustezza

        puliziaLista = ", ".join(domandeSaltate)
        storicoPassword.append([passwordSalvata, punteggioRobustezza, "Generata"])
        storicoPasswordGenerate.append(passwordSalvata)
        
        print("\n---------- RIEPILOGO STAMPA DI GENERAZIONE PASSWORD... ----------")
        print(f"✅ SUCCESS: Successo password sicura generata correttamente: {passwordSalvata}")
        if not domandeSaltate:
            print(f"ℹ️ INFO: Utente non hai saltato nessuna domanda digitando (s) a tutte.")
        else:
            print(f"ℹ️ INFO: Utente hai saltato digitando l'opzione (n) le domande: ({puliziaLista}).")
        if counterDomandaSaltata > 0:
            print(f"ℹ️ INFO: Utente abbiamo contato che hai saltato digitando l'opzione (n): {counterDomandaSaltata} DOMANDE.")
        print("-----------------------------------------------------------------")
    elif sceltaMenu == "cp":
        print("\n---------- AVVIANDO IL SISTEMA DI CONTROLLO INTEGRITÀ PASSWORD (cp)... ----------")
        punteggioRobustezza = 0
        passwordUtente = input("> Utente ricevuto ti chiediamo di inserire una password da te nota per fare il controllo ROBUSTEZZA: ")

        if len(passwordUtente) >= 20:
            punteggioRobustezza += 4
        elif len(passwordUtente) >= 14:
            punteggioRobustezza += 2
        elif len(passwordUtente) < 12:
            print("⚠️ ATTENZIONE: Sotto i 12 caratteri sei vulnerabile, ti consigliamo assolutamente il cambio password.")

        for carattere in passwordUtente:
            if carattere in lettereAlfabetoMaiuscole:
                punteggioRobustezza += 1
                break
        for carattere in passwordUtente:
            if carattere in lettereAlfabetoMinuscole:
                punteggioRobustezza += 1
                break
        for carattere in passwordUtente:
            if carattere in valoriNumerici:
                punteggioRobustezza += 1
                break
        for carattere in passwordUtente:
            if carattere in tuttiCaratteriSpeciali:
                punteggioRobustezza += 1
                break

        if len(passwordUtente) >= 12 and punteggioRobustezza >= 4:
            punteggioRobustezza += 2

        if passwordUtente in storicoPasswordGenerate:
            print("\n---------------------------------------------------------------------------------------------------- 🏆 -")
            print("🤩 GRAZIE: Wow utente abbiamo appena notato che la password da te inserita è stata generata dal nostro tool ti ringraziamo!")
            print("---------------------------------------------------------------------------------------------------------")
            storicoPassword.append([passwordUtente, punteggioRobustezza, "Generata"])
        else:
            storicoPassword.append([passwordUtente, punteggioRobustezza, "Manuale"])

        ultimoPunteggioCalcolato = punteggioRobustezza
        lunghezzaPassword = len(passwordUtente)

        print("\n---------- RIEPILOGO STAMPA DI CONTROLLO ROBUSTEZZA PASSWORD... ----------")
        print(f"ℹ️ INFO: la password inserita contiene ({lunghezzaPassword}) caratteri.")
        print(f"ℹ️ INFO: Punteggio calcolato e stimato rispetto i criteri NIST (National Institute of Standards and Technology): {punteggioRobustezza} / 10")
        if 0 <= punteggioRobustezza <= 3:
            print(f"🔴 PASSWORD PERICOLOSA: Violabile in pochi millisecondi tramite attacchi Brute-Force automatizzati. Da cambiare immediatamente su qualsiasi sito!")
        elif 4 <= punteggioRobustezza <= 6:
            print(f"🟡 PASSWORD MEDIO-DEBOLE: Resiste ai tentativi di accesso più banali, ma è vulnerabile ai moderni sistemi di calcolo o ad attacchi basati su dizionario.")
        elif 7 <= punteggioRobustezza <= 8:
            print(f"🟢 PASSWORD SICURA: Ottimo livello di protezione. Rispetta gli standard consigliati per la maggior parte degli account personali e social.")
        elif 9 <= punteggioRobustezza <= 10:
            print(f"🛡️ PASSWORD BLINDATA: Password d'élite, eccellente e impenetrabile. Ideale per la protezione di dati sensibili come email principali, home banking o wallet.")
        print("---------------------------------------------------------------------------")
    elif sceltaMenu == "ds":
        if ultimoPunteggioCalcolato == -1:
            print("⚠️ ATTENZIONE: Utente ci dispiace non hai ancora calcolato la robustezza di nessuna password torna al menu principale.")
            continue

        print("\n---------- REPORT COMPATIBILITÀ E DESTINAZIONE SITI ----------")
        print(f"🔑 Ultimo punteggio analizzato: {ultimoPunteggioCalcolato} / 10")
        print("--------------------------------------------------------------")
        print(f"📊 DETTAGLI DELLA PASSWORD:")
        if 0 <= ultimoPunteggioCalcolato <= 3:
            print("🔴 • 🌐 SITI CONCESSi: Nessuno (❌)")
            print("🔴 • ℹ️ INFO: Questa password è troppo debole. Se la usi su qualsiasi sito, rischi che un hacker la trovi e provi a usarla sui tuoi profili principali.")
        elif 4 <= ultimoPunteggioCalcolato <= 6:
            print(r"""🟡 • 🌐 SITI CONCESSi: 
• Forum pubblici,
• siti di notizie,
• iscrizioni a newsletter temporanee,
piattaforme dove non sono salvati dati di pagamento o documenti personali.""")
            print("🟡 • ℹ️ INFO: VIETATO l'uso su Amazon, PayPal, Social Network principali (Instagram, TikTok) o email.")
        elif 7 <= ultimoPunteggioCalcolato <= 8:
            print(r"""🟢 • 🌐 SITI CONCESSi: 
• Social Network (Instagram, Facebook), 
• piattaforme di streaming (Netflix, Spotify),
• siti di e-commerce (Amazon, eBay, a patto di avere l'autenticazione a due fattori attiva).""")
            print("🟢 • ℹ️ INFO: Ottima per la vita digitale di tutti i giorni, ma per la massima sicurezza dei tuoi risparmi si può fare di meglio.")
        elif 9 <= ultimoPunteggioCalcolato <= 10:
            print("🛡️ • 🌐 SITI CONCESSi: Qualsiasi sito web esistente sul pianeta.")
            print(r"""🛡️ • ℹ️ INFO: Home Banking (Conto della banca),
• Email principale (Gmail, Outlook) che usi come recupero per tutti gli altri siti,
• Wallet di criptovalute,
Account di lavoro o scolastici sensibili.""")
        print("--------------------------------------------------------------")
        print(r"""⚠️ NOTA DI SICUREZZA: Anche se la password è eccellente, ricordati di non riutilizzarla MAI
su più siti web. Se un sito viene hackerato, la tua password blindata
diventerà pubblica!""")
        print("--------------------------------------------------------------")
    elif sceltaMenu == "as":
        if not storicoPassword:
            print("⚠️ ATTENZIONE: Ehy utente lo storico delle password ci risulta vuoto genera o controlla una password per continuare.")
            continue

        totalePassword = len(storicoPassword)
        sommaPunteggi = 0
        passwordPericolose = 0
        passwordMedioDeboli = 0
        passwordSicure = 0
        passwordBlindate = 0

        for password in storicoPassword:
            punti = password[1]
            sommaPunteggi += punti

            if 0 <= punti <= 3:
                passwordPericolose += 1
            elif 4 <= punti <= 6:
                passwordMedioDeboli += 1
            elif 7 <= punti <= 8:
                passwordSicure += 1
            elif 9 <= punti <= 10:
                passwordBlindate += 1
        mediaDellaRobustezza = sommaPunteggi / totalePassword
        print("\n---------- RIEPILOGO STATISTICHE E STORICO SESSIONE ----------")
        print(f"ℹ️ INFO: Password totali esaminate in questa sessione: {totalePassword}")
        print(f"ℹ️ INFO: Media della robustezza delle password in questa sessione: {mediaDellaRobustezza:.1f}")
        print("\n📶 LIVELLI DI SICUREZZA CALCOLATI IN QUESTA SESSIONE:")
        print(f"🔴 PASSWORD PERICOLOSE: {passwordPericolose}")
        print(f"🟡 PASSWORD MEDIO-DEBOLI: {passwordMedioDeboli}")
        print(f"🟢 PASSWORD SICURE: {passwordSicure}")
        print(f"🛡️ PASSWORD BLINDATE: {passwordBlindate}")
        print("\n📋 ELENCO COMPLETO DELLE PASSWORD IN MEMORIA:")

        for indice, elemento in enumerate(storicoPassword, start=1):
            pwd_testo = elemento[0]
            punti = elemento[1]
            tag_originario = elemento[2]

            if punti <= 3: emoji = "🔴"
            elif punti <= 6: emoji = "🟡"
            elif punti <= 8: emoji = "🟢"
            else: emoji = "🛡️"

            print(f"{indice}. {pwd_testo} ➔  Punteggio: {punti}/10 ({emoji}) [{tag_originario}]")
        print("------------------------------------------------------------------")
    elif sceltaMenu == "e":
        print("\n---------- CARICANDO IL SISTEMA DI USCITA... ----------")
        print(f"⚙️ SISTEMA: Spegnimento in corso... Alla prossima.")
        sys.exit()
    else:
        print(f"❌ ERROR: Attento utente ! hai appena inserito un comando non valido. Riprova...")