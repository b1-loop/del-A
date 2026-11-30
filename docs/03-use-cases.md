# 03 – Use cases

Use cases för Serviceloggen. Det som bygger på antaganden är markerat med **(KF-n)**, vilket betyder att kundfråga n kan ändra det. Use cases uppdateras när kunden har svarat.

## Aktörer
| Aktör | Beskrivning |
|---|---|
| Personal | Personal ombord och i hamn, t.ex. Ida, servicevärd. Loggar och uppdaterar problem. |
| Skiftledare | Ansvarar för ett skift, t.ex. Anton. Kan göra allt som personalen kan, och dessutom lämna över och skicka meddelanden. |
| Ruttansvarig | Följer upp problem över tid för en eller flera rutter. |
| Passagerare | Läser meddelanden för sin avgång. Loggar inte in **(KF-8)**. |

## Use case-diagram
```mermaid
flowchart LR
  P([Personal])
  S([Skiftledare])
  R([Ruttansvarig])
  PA([Passagerare])

  subgraph Serviceloggen
    UC0((UC-0 Logga in))
    UC1((UC-1 Logga problem))
    UC2((UC-2 Uppdatera status<br/>på problem))
    UC3((UC-3 Lämna över skift))
    UC4((UC-4 Kvittera överlämning))
    UC5((UC-5 Se återkommande<br/>problem))
    UC6((UC-6 Skicka meddelande<br/>till passagerare))
    UC7((UC-7 Läsa meddelanden))
  end

  P --- UC0
  P --- UC1
  P --- UC2
  S --- UC0
  S --- UC1
  S --- UC2
  S --- UC3
  S --- UC4
  S --- UC6
  R --- UC0
  R --- UC5
  PA --- UC7

  UC1 -. include .-> UC0
  UC3 -. include .-> UC0
  UC5 -. include .-> UC0
  UC6 -. include .-> UC0
  UC6 -. extend .-> UC7
```
Skiftledaren ärver allt som personalen kan göra. Alla use cases utom UC-7 kräver inloggning.

---

## UC-0: Logga in
- **Aktör:** Personal, Skiftledare, Ruttansvarig
- **Förvillkor:** Användaren har ett konto med en roll.
- **Huvudflöde:**
  1. Användaren öppnar Serviceloggen i sin telefon **(KF-2)**.
  2. Användaren anger anställningsnummer och lösenord.
  3. Systemet kontrollerar uppgifterna och användarens roll.
  4. Systemet visar startvyn för rollen: Personal och Skiftledare ser sin avgång, Ruttansvarig ser mönstervyn.
- **Alternativa flöden:**
  - 3a. Användaren är redan inloggad på enheten: systemet hoppar direkt till steg 4.
- **Felflöden:**
  - 3b. Fel uppgifter: systemet visar "Fel anställningsnummer eller lösenord" utan att avslöja vilket av dem som var fel.
  - 3c. För många misslyckade försök: kontot låses tillfälligt.
  - 3d. Ingen uppkoppling: systemet visar att inloggning kräver nätverk **(KF-10)**.

---

## UC-1: Logga problem
- **Aktör:** Personal (även Skiftledare)
- **Förvillkor:** Användaren är inloggad och kopplad till en pågående avgång.
- **Huvudflöde:**
  1. Användaren väljer "Logga problem".
  2. Systemet fyller i avgången automatiskt.
  3. Användaren väljer kategori, anger plats och skriver en beskrivning.
  4. Användaren sparar.
  5. Systemet sparar problemet med status "Ej åtgärdat", tid och vem som loggade.
  6. Problemet syns i listan över öppna problem för avgången.
- **Alternativa flöden:**
  - 3a. Samma plats och kategori har redan ett öppet problem: systemet föreslår att användaren lägger till en kommentar på det i stället för att skapa en dubblett.
  - 5a. Samma problem har loggats tidigare på andra avgångar: problemet markeras som återkommande **(KF-6)**. Ett problem på en plats utanför avgången, t.ex. i terminalen, loggas på terminalen **(KF-3)**.
  - 3b. Användaren bifogar en bild.
- **Felflöden:**
  - 4a. Plats eller beskrivning saknas: systemet visar vad som saknas och sparar inte.
  - 4b. Problemet gäller säkerhet: systemet visar att det ska rapporteras via säkerhetsrutinen och inte här **(KF-9)**.
  - 5b. Ingen uppkoppling: problemet sparas lokalt och skickas när nätverket är tillbaka **(KF-10)**.

---

## UC-2: Uppdatera status på problem
- **Aktör:** Personal, Skiftledare
- **Förvillkor:** Användaren är inloggad. Problemet finns och är inte stängt.
- **Huvudflöde:**
  1. Användaren öppnar ett problem.
  2. Systemet visar beskrivning, status, historik och om problemet är återkommande.
  3. Användaren skriver vad som gjordes och väljer "Åtgärdat".
  4. Systemet sparar den nya statusen, kommentaren, tiden och vem som ändrade.
- **Alternativa flöden:**
  - 3a. Användaren väljer "Oklart" eller "Pågår" i stället. Då krävs ingen kommentar **(KF-5)**.
  - 3b. Användaren lägger bara till en kommentar utan att ändra status.
- **Felflöden:**
  - 3c. "Åtgärdat" utan kommentar: systemet nekar och ber användaren beskriva vad som gjordes.
  - 4a. Någon annan har ändrat problemet under tiden: systemet visar den senaste versionen och ber användaren försöka igen.

---

## UC-3: Lämna över skift
- **Aktör:** Skiftledare
- **Förvillkor:** Skiftledaren är inloggad och har ett pågående skift.
- **Huvudflöde:**
  1. Skiftledaren väljer "Överlämning".
  2. Systemet listar alla öppna problem för avgången eller avgångarna under skiftet.
  3. Skiftledaren skriver en kommentar till nästa skift.
  4. Skiftledaren väljer "Lämna över".
  5. Systemet sparar överlämningen och meddelar nästa skiftledare.
- **Alternativa flöden:**
  - 2a. Inga öppna problem: systemet visar det, och överlämningen kan göras med bara en kommentar.
  - 3a. Skiftledaren väljer bort problem som inte ska följa med, t.ex. ett problem som löses innan skiftet slutar.
- **Felflöden:**
  - 5a. Ingen nästa skiftledare är utsedd: överlämningen sparas och visas för den som loggar in som skiftledare härnäst.
  - 5b. Ingen uppkoppling: överlämningen sparas lokalt och skickas när nätverket är tillbaka **(KF-10)**.

---

## UC-4: Kvittera överlämning
- **Aktör:** Skiftledare (mottagande)
- **Förvillkor:** Det finns en överlämning till skiftledaren som inte är kvitterad.
- **Huvudflöde:**
  1. Skiftledaren loggar in och ser att det finns en ny överlämning.
  2. Skiftledaren läser de öppna problemen och kommentaren.
  3. Skiftledaren väljer "Kvittera".
  4. Systemet sparar vem som kvitterade och när. Den som lämnade över ser att överlämningen är kvitterad.
- **Alternativa flöden:**
  - 2a. Skiftledaren har frågor om ett problem och lägger till en kommentar på det innan kvitteringen.
- **Felflöden:**
  - 3a. Överlämningen är inte kvitterad efter en viss tid: systemet påminner skiftledaren.

---

## UC-5: Se återkommande problem
- **Aktör:** Ruttansvarig
- **Förvillkor:** Den ruttansvariga är inloggad och har ansvar för minst en rutt.
- **Huvudflöde:**
  1. Den ruttansvariga öppnar mönstervyn.
  2. Den ruttansvariga väljer rutt och period, t.ex. senaste 30 dagarna.
  3. Systemet visar antal problem per kategori och en lista över de mest återkommande problemen.
  4. Den ruttansvariga öppnar ett problem för att se historiken och vilka åtgärder som har gjorts.
- **Alternativa flöden:**
  - 2a. Den ruttansvariga filtrerar på fartyg eller kategori.
- **Felflöden:**
  - 3a. Inga problem under perioden: systemet visar ett tomt läge och föreslår en längre period.
  - 2b. Den ruttansvariga försöker se en rutt som hen inte ansvarar för: systemet nekar.

---

## UC-6: Skicka meddelande till passagerare
- **Aktör:** Skiftledare **(KF-1)**
- **Förvillkor:** Skiftledaren är inloggad och det finns en pågående eller kommande avgång.
- **Huvudflöde:**
  1. Skiftledaren väljer "Meddelande".
  2. Systemet fyller i avgången automatiskt.
  3. Skiftledaren skriver ett kort meddelande och väljer hur länge det ska visas.
  4. Skiftledaren förhandsgranskar och skickar.
  5. Systemet publicerar meddelandet för passagerarna på avgången.
- **Alternativa flöden:**
  - 4a. Skiftledaren tar bort eller ändrar ett publicerat meddelande, t.ex. om restaurangen ändå håller öppet.
- **Felflöden:**
  - 3a. Meddelandet är tomt eller för långt: systemet sparar inte och visar varför.
  - 3b. Meddelandet innehåller något som inte hör hemma i ett passagerarmeddelande, t.ex. personuppgifter: systemet varnar.
  - 5a. Publiceringen misslyckas: systemet visar det och låter skiftledaren försöka igen.

---

## UC-7: Läsa meddelanden
- **Aktör:** Passagerare
- **Förvillkor:** Passageraren reser med en avgång som har meddelanden **(KF-8)**.
- **Huvudflöde:**
  1. Passageraren öppnar meddelandesidan för sin resa.
  2. Systemet visar aktiva meddelanden för avgången, nyast först.
- **Alternativa flöden:**
  - 2a. Inga aktiva meddelanden: systemet visar att det inte finns något nytt.
- **Felflöden:**
  - 2b. Meddelandet har gått ut: det visas inte längre.
