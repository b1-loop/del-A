# 03 – Use cases

Use cases för Serviceloggen, uppdaterade efter kundens svar i [02 – Kundfrågor](02-kundfragor.md). Hänvisningar som **(KF-n)** visar vilket svar ett flöde kommer från. **(S-n)** är kundens svar till andra i klassen om samma case.

## Aktörer
| Aktör | Beskrivning |
|---|---|
| Personal | Besättning ombord, t.ex. Ida, servicevärd, och hamnpersonal i terminalen. Var och en är kopplad till en arbetsplats: ett fartyg eller en terminal **(KF-3)**. Loggar och kommenterar problem, och kan rätta sina egna problem under samma skift **(S6)**. |
| Skiftledare | Ansvarar för ett skift, alltså en avgång, t.ex. Anton. Kan göra allt som personalen kan, och dessutom stänga problem, lämna över skift och skicka meddelanden till passagerare **(KF-1)**. |
| Ruttansvarig | Följer upp problem över tid för en eller flera rutter, t.ex. Sara. Läser men ändrar inget. |
| Passagerare | Läser meddelanden för sin avgång på en publik sida, utan inloggning **(KF-8)**. |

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
    UC2((UC-2 Stänga problem))
    UC3((UC-3 Lämna över skift))
    UC4((UC-4 Kvittera överlämning))
    UC5((UC-5 Se återkommande<br/>problem))
    UC6((UC-6 Skicka meddelande<br/>till passagerare))
    UC7((UC-7 Läsa meddelanden))
    UC8((UC-8 Söka i arkivet))
    UC9((UC-9 Rätta problem))
  end

  P --- UC0
  P --- UC1
  P --- UC8
  P --- UC9
  S --- UC0
  S --- UC1
  S --- UC2
  S --- UC3
  S --- UC4
  S --- UC9
  S --- UC6
  S --- UC8
  R --- UC0
  R --- UC5
  R --- UC8
  PA --- UC7

  UC1 -. include .-> UC0
  UC2 -. include .-> UC0
  UC3 -. include .-> UC0
  UC5 -. include .-> UC0
  UC6 -. include .-> UC0
  UC8 -. include .-> UC0
  UC6 -. extend .-> UC7
```
Skiftledaren ärver allt som personalen kan göra. Alla use cases utom UC-7 kräver inloggning.

---

## UC-0: Logga in
- **Aktör:** Personal, Skiftledare, Ruttansvarig
- **Förvillkor:** Användaren har ett eget konto med en roll och, för personal och skiftledare, en arbetsplats **(KF-2)**.
- **Huvudflöde:**
  1. Användaren öppnar Serviceloggen i sin jobbtelefon.
  2. Användaren anger anställningsnummer och lösenord.
  3. Systemet kontrollerar uppgifterna, rollen och arbetsplatsen.
  4. Systemet visar startvyn för rollen: Personal och Skiftledare ser de öppna problemen på sin arbetsplats, och Ruttansvarig ser mönstervyn.
- **Alternativa flöden:**
  - 3a. Användaren är redan inloggad i telefonen: systemet hoppar direkt till steg 4.
- **Felflöden:**
  - 3b. Fel uppgifter: systemet visar "Fel anställningsnummer eller lösenord" utan att avslöja vilket av dem som var fel.
  - 3c. För många misslyckade försök: kontot låses tillfälligt.

---

## UC-1: Logga problem
- **Aktör:** Personal (även Skiftledare)
- **Förvillkor:** Användaren är inloggad och kopplad till en arbetsplats.
- **Huvudflöde:**
  1. Användaren väljer "Logga problem".
  2. Systemet fyller i arbetsplatsen automatiskt. På ett fartyg fylls också den pågående avgången i.
  3. Användaren väljer kategori. Systemet visar samtidigt en tydlig hänvisning: säkerhetsfrågor loggas inte här utan via säkerhetsrapporteringen **(KF-9)**.
  4. Användaren anger plats, t.ex. "Hytt 7312", väljer svårighetsgrad (Låg, Medel eller Hög, inget är förvalt) och skriver en kort beskrivning **(S3)**.
  5. Användaren sparar.
  6. Systemet sparar problemet med status "Öppen", tid och vem som loggade.
  7. Problemet syns i listan över öppna problem på arbetsplatsen och följer med till nästa avgång tills det stängs. Problem med svårighetsgrad Hög visas överst i listan **(S8)**.
- **Alternativa flöden:**
  - 5a. Det finns redan ett *öppet* problem med samma kategori och plats: systemet visar det och föreslår att användaren lägger till en kommentar på det i stället. Användaren kan ändå spara ett nytt.
  - 6a. Samma kategori och plats har loggats inom de senaste 30 dagarna: problemet markeras som **återkommande** och syns för ruttansvarig **(KF-6)**.
  - 4a. Användaren lägger bara till en kommentar på ett befintligt problem i stället för att logga ett nytt.
- **Felflöden:**
  - 5b. Kategori, plats, svårighetsgrad eller beskrivning saknas: systemet visar vad som saknas och sparar inte.
  - 5c. Användaren försöker logga ett problem på en annan arbetsplats än sin egen: systemet nekar.

---

## UC-2: Stänga problem
- **Aktör:** Skiftledare **(KF-1)**
- **Förvillkor:** Skiftledaren är inloggad. Problemet är öppet och finns på skiftledarens arbetsplats.
- **Huvudflöde:**
  1. Skiftledaren öppnar ett problem.
  2. Systemet visar beskrivning, svårighetsgrad, status, historik och om problemet är återkommande.
  3. Skiftledaren skriver kort vad som gjordes **(KF-5)**.
  4. Skiftledaren väljer "Åtgärdad".
  5. Systemet sparar statusen, kommentaren, tiden och vem som stängde. Problemet arkiveras och försvinner från listan över öppna problem **(KF-4)**.
- **Alternativa flöden:**
  - 4a. Problemet går inte att lösa med det som finns ombord, t.ex. en trasig dörr som kräver varvet: skiftledaren väljer "Kan inte åtgärdas ombord". Det arkiveras på samma sätt och syns för ruttansvarig.
- **Felflöden:**
  - 3a. Ingen kommentar: systemet nekar och ber skiftledaren skriva vad som gjordes.
  - 1a. En person med rollen Personal försöker stänga ett problem: knappen finns inte, och API:t nekar med 403 om någon försöker ändå.
  - 5a. Någon annan har ändrat problemet under tiden: systemet visar den senaste versionen och ber skiftledaren försöka igen.

---

## UC-3: Lämna över skift
- **Aktör:** Skiftledare
- **Förvillkor:** Skiftledaren är inloggad och har ett pågående skift. Ett skift är en avgång: på fartyget den avgång som pågår, och i terminalen den avgång som terminalen betjänar.
- **Huvudflöde:**
  1. Skiftledaren väljer "Överlämning".
  2. Systemet listar alla öppna problem på arbetsplatsen, återkommande först.
  3. Skiftledaren skriver en kommentar till nästa skift.
  4. Skiftledaren väljer "Lämna över".
  5. Systemet sparar överlämningen och meddelar nästa skiftledare.
- **Alternativa flöden:**
  - 2a. Inga öppna problem: systemet visar det, och överlämningen kan göras med bara en kommentar.
- **Felflöden:**
  - 5a. Ingen nästa skiftledare är utsedd: överlämningen sparas och visas för den som loggar in som skiftledare på arbetsplatsen härnäst.
  - 4a. Skiftledaren försöker lämna över ett skift som inte är hens eget: systemet nekar.

Alla öppna problem följer alltid med. Skiftledaren kan inte välja bort något, eftersom det viktigaste för kunden är att inget försvinner vid skiftbytet **(KF-7)**.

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
  - 3a. Överlämningen är inte kvitterad efter 30 minuter: systemet påminner skiftledaren.

---

## UC-5: Se återkommande problem
- **Aktör:** Ruttansvarig
- **Förvillkor:** Den ruttansvariga är inloggad och har ansvar för minst en rutt.
- **Huvudflöde:**
  1. Den ruttansvariga öppnar mönstervyn.
  2. Den ruttansvariga väljer rutt och period. Senaste 30 dagarna är förvalt.
  3. Systemet visar antal problem per kategori, och för varje fartyg på rutten en lista med de fem vanligaste återkommande problemen under perioden, det vanligaste först **(S4, KF-6)**. Terminalen har en egen lista.
  4. Den ruttansvariga öppnar ett problem för att se historiken och vilka åtgärder som har gjorts.
- **Alternativa flöden:**
  - 2a. Den ruttansvariga filtrerar på en arbetsplats, t.ex. ett visst fartyg eller en terminal: systemet visar bara den arbetsplatsens lista och antal.
  - 3b. En arbetsplats har inga återkommande problem under perioden: systemet visar det under arbetsplatsens namn.
- **Felflöden:**
  - 3a. Inga problem under perioden: systemet visar ett tomt läge och föreslår en längre period.
  - 2b. Den ruttansvariga försöker se en rutt som hen inte ansvarar för: systemet nekar.

---

## UC-6: Skicka meddelande till passagerare
- **Aktör:** Skiftledare **(KF-1)**
- **Förvillkor:** Skiftledaren är inloggad och arbetar på ett fartyg med en pågående eller kommande avgång.
- **Huvudflöde:**
  1. Skiftledaren väljer "Meddelande".
  2. Systemet fyller i avgången automatiskt.
  3. Skiftledaren skriver ett kort meddelande, högst 200 tecken, och väljer hur länge det ska visas **(KF-8)**.
  4. Skiftledaren förhandsgranskar och skickar.
  5. Systemet publicerar meddelandet på avgångens publika sida.
- **Alternativa flöden:**
  - 4a. Skiftledaren tar bort ett publicerat meddelande, t.ex. om restaurangen ändå håller öppet.
- **Felflöden:**
  - 3a. Meddelandet är tomt eller längre än 200 tecken: systemet sparar inte och visar varför.
  - 1a. En person med rollen Personal försöker skicka ett meddelande: systemet nekar.
  - 5a. Publiceringen misslyckas: systemet visar det och låter skiftledaren försöka igen.

---

## UC-7: Läsa meddelanden
- **Aktör:** Passagerare
- **Förvillkor:** Passageraren har länken till avgångens publika sida, t.ex. via en QR-kod ombord **(KF-8)**.
- **Huvudflöde:**
  1. Passageraren öppnar sidan för sin avgång.
  2. Systemet visar aktiva meddelanden för avgången, nyast först.
- **Alternativa flöden:**
  - 2a. Inga aktiva meddelanden: systemet visar att det inte finns något nytt.
- **Felflöden:**
  - 1a. Koden till avgången finns inte: systemet visar "Avgången hittades inte" utan att avslöja något annat.
  - 2b. Meddelandet har gått ut: det visas inte längre.

---

## UC-8: Söka i arkivet
- **Aktör:** Personal, Skiftledare, Ruttansvarig
- **Förvillkor:** Användaren är inloggad.
- **Huvudflöde:**
  1. Användaren öppnar "Arkiv".
  2. Användaren söker på t.ex. plats eller kategori och väljer en period, högst ett år bakåt som standard **(KF-4)**.
  3. Systemet visar stängda problem på användarens arbetsplats, eller på rutten för ruttansvarig.
  4. Användaren öppnar ett problem och ser vad som gjordes förra gången.
- **Alternativa flöden:**
  - 2a. Användaren kommer till arkivet från ett återkommande problem: sökningen är redan ifylld med samma kategori och plats.
- **Felflöden:**
  - 3a. Inga träffar: systemet visar det och föreslår en bredare sökning.
  - 3b. Användaren försöker söka på en annan arbetsplats än sin egen: systemet nekar.

---

## UC-9: Rätta problem
- **Aktör:** Personal (den som loggade problemet), Skiftledare **(S6)**
- **Förvillkor:** Användaren är inloggad. Problemet är öppet och finns på användarens arbetsplats.
- **Huvudflöde:**
  1. Användaren öppnar ett problem som hen själv loggade under det skift som pågår.
  2. Användaren väljer "Rätta".
  3. Systemet visar formuläret ifyllt med kategori, plats, svårighetsgrad och beskrivning.
  4. Användaren ändrar det som var fel och sparar.
  5. Systemet sparar de nya uppgifterna och lägger en händelse i historiken: vem som rättade, när, och vad som stod förut. Inget raderas.
  6. Om kategorin eller platsen ändrades räknar systemet om ifall problemet är återkommande.
- **Alternativa flöden:**
  - 1a. Användaren är skiftledare: hen får rätta alla öppna problem på sin arbetsplats, oavsett vem som loggade dem och under vilket skift.
  - 4a. Användaren sparar utan att ha ändrat något: inget sparas och ingen händelse läggs till.
- **Felflöden:**
  - 2a. Problemet loggades av någon annan, eller under ett tidigare skift: personalen ser inte "Rätta", och ett anrop direkt till API:t nekas.
  - 2b. Problemet är stängt: det kan inte rättas av någon. Det ligger i arkivet.
  - 4b. Kategori, plats, svårighetsgrad eller beskrivning saknas: systemet visar vad som saknas och sparar inte.
  - 4c. Någon annan har ändrat problemet under tiden: systemet nekar och visar den senaste versionen.

"Samma skift" betyder att det skift som pågick på arbetsplatsen när problemet loggades fortfarande pågår. Ett problem som loggades när inget skift pågick kan bara rättas av skiftledaren.
