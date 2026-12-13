# 04 – User stories

User stories för Serviceloggen, byggda på kundens svar i [02 – Kundfrågor](02-kundfragor.md) (KF-1 till KF-10 är svaren på mina frågor, S1 till S10 är kundens svar till andra i klassen om samma case) och use casen i [03 – Use cases](03-use-cases.md). Varje story finns också som en issue i [GitHub Project](https://github.com/users/b1-loop/projects/15), som sub-issue till sin epic.

**Prioritering (MoSCoW)** enligt kundfråga 7: logga och lämna över problem är viktigast, mönster kommer i andra hand och passagerarmeddelanden sist.

| Prioritet | Betyder | Stories |
|---|---|---|
| **Must** | Utan det här fungerar inte första versionen | US-1.1, US-1.2, US-1.4, US-1.5, US-1.6, US-1.7, US-2.1, US-2.2, US-5.1, US-5.2 |
| **Should** | Viktigt, men första versionen går att använda utan det | US-1.3, US-1.8, US-3.1, US-3.2, US-3.3 |
| **Could** | Bra att ha om tiden räcker | US-2.3, US-4.1, US-4.2, US-4.3 |
| **Won't** (nu) | Inte i första versionen | Offline-stöd (kundfråga 10) |

## Översikt
Kolumnen **Vy** pekar på vyn i [wireframes](05-design/wireframes.md) där storyn syns. **Issue** är storyns issue i repot `del-B`, där acceptanskriterierna står som en checklista med en länk till use caset.

| ID | Story | Roll | Prioritet | Use case | Vy | Issue |
|---|---|---|---|---|---|---|
| US-1.1 | Logga ett problem på min arbetsplats | Personal | Must | UC-1 | V3 | [#6](https://github.com/b1-loop/del-B/issues/6) |
| US-1.2 | Se en hänvisning till säkerhetsrapporteringen | Personal | Must | UC-1 | V3 | [#7](https://github.com/b1-loop/del-B/issues/7) |
| US-1.3 | Få en varning om problemet redan är loggat | Personal | Should | UC-1 | V3 | [#8](https://github.com/b1-loop/del-B/issues/8) |
| US-1.4 | Se öppna problem på min arbetsplats | Personal | Must | UC-1, UC-3 | V2 | [#9](https://github.com/b1-loop/del-B/issues/9) |
| US-1.5 | Kommentera ett problem | Personal | Must | UC-1 | V4 | [#10](https://github.com/b1-loop/del-B/issues/10) |
| US-1.6 | Stänga ett problem med en kommentar | Skiftledare | Must | UC-2 | V4 | [#11](https://github.com/b1-loop/del-B/issues/11) |
| US-1.7 | Logga problem i terminalen | Personal i hamn | Must | UC-1 | V2, V3 | [#12](https://github.com/b1-loop/del-B/issues/12) |
| US-1.8 | Rätta mitt eget problem samma skift | Personal, Skiftledare | Should | UC-9 | V4, V4b | [#91](https://github.com/b1-loop/del-B/issues/91) |
| US-2.1 | Lämna över mitt skift | Skiftledare | Must | UC-3 | V5 | [#13](https://github.com/b1-loop/del-B/issues/13) |
| US-2.2 | Kvittera en överlämning | Skiftledare | Must | UC-4 | V5 | [#14](https://github.com/b1-loop/del-B/issues/14) |
| US-2.3 | Få en påminnelse om en okvitterad överlämning | Skiftledare | Could | UC-4 | V2, V5 | [#15](https://github.com/b1-loop/del-B/issues/15) |
| US-3.1 | Se att ett problem är återkommande | Personal, Ruttansvarig | Should | UC-1, UC-5 | V2, V4 | [#16](https://github.com/b1-loop/del-B/issues/16) |
| US-3.2 | Se de fem vanligaste återkommande problemen per fartyg | Ruttansvarig | Should | UC-5 | V6 | [#17](https://github.com/b1-loop/del-B/issues/17) |
| US-3.3 | Söka bland stängda problem | Personal, Skiftledare, Ruttansvarig | Should | UC-8 | V9 | [#18](https://github.com/b1-loop/del-B/issues/18) |
| US-4.1 | Skicka ett meddelande till passagerarna | Skiftledare | Could | UC-6 | V7 | [#19](https://github.com/b1-loop/del-B/issues/19) |
| US-4.2 | Läsa meddelanden för min avgång | Passagerare | Could | UC-7 | V8 | [#20](https://github.com/b1-loop/del-B/issues/20) |
| US-4.3 | Ta bort ett meddelande | Skiftledare | Could | UC-6 | V7 | [#21](https://github.com/b1-loop/del-B/issues/21) |
| US-5.1 | Logga in med min egen inloggning | Alla anställda | Must | UC-0 | V1 | [#22](https://github.com/b1-loop/del-B/issues/22) |
| US-5.2 | Bara se min egen arbetsplats | Alla anställda | Must | UC-0 | V2 | [#23](https://github.com/b1-loop/del-B/issues/23) |

---

## Epic 1: Logga och stänga problem

### US-1.1 – Logga ett problem på min arbetsplats (Must)
Som **servicevärd ombord (Ida)** vill jag **logga ett problem i mobilen med kategori, plats, svårighetsgrad och beskrivning** så att **det inte försvinner och nästa skift vet om det**.

**Acceptanskriterier**
- Givet att jag är inloggad och arbetar på M/S Nordvåg, när jag väljer kategori "Hytt", skriver plats "Hytt 7312", väljer svårighetsgrad "Hög" och skriver en beskrivning och sparar, så sparas problemet med status "Öppen", svårighetsgraden, fartyget, den pågående avgången, tiden och mitt namn.
- Givet att kategori, plats, svårighetsgrad eller beskrivning saknas, när jag sparar, så sparas inget och jag ser vad som saknas.
- Givet att jag öppnar formuläret, när jag kommer till svårighetsgrad, så kan jag välja Låg, Medel eller Hög, och inget är förvalt **(S3)**.
- Givet att jag använder en mobil med en skärmbredd på 360 px, när jag loggar ett problem, så kan jag göra hela flödet utan att zooma eller scrolla i sidled **(KF-2)**.

### US-1.2 – Se en hänvisning till säkerhetsrapporteringen (Must)
Som **personal** vill jag **se direkt att säkerhetsfrågor inte loggas här** så att **en säkerhetsfråga hamnar i rätt system och inte försvinner i serviceloggen** **(KF-9)**.

**Acceptanskriterier**
- Givet att jag loggar ett problem, när jag kommer till kategorivalet, så ser jag en tydlig hänvisning till säkerhetsrapporteringen innan jag sparar.
- Givet kategorilistan, när jag öppnar den, så finns ingen kategori som heter "Säkerhet".

### US-1.3 – Få en varning om problemet redan är loggat (Should)
Som **personal** vill jag **få veta om samma problem redan är öppet** så att **samma hytt inte anmäls tio gånger** och jag kan kommentera det befintliga i stället.

**Acceptanskriterier**
- Givet att "Hytt 7312" i kategorin "Hytt" redan är öppet på mitt fartyg, när jag försöker logga samma kategori och plats, så ser jag det befintliga problemet och kan välja "Kommentera befintligt" eller "Spara ändå".
- Givet att jag skriver platsen som "hytt  7312" med andra versaler eller fler mellanslag, när systemet jämför, så räknas den som samma plats.

### US-1.4 – Se öppna problem på min arbetsplats (Must)
Som **personal** vill jag **se alla öppna problem på mitt fartyg eller i min terminal** så att **jag vet vad som redan är känt när en passagerare frågar**.

**Acceptanskriterier**
- Givet att jag loggar in, när startvyn visas, så ser jag alla öppna problem på min arbetsplats, och varje problem visar sin svårighetsgrad.
- Givet att det finns öppna problem med olika svårighetsgrad, när listan visas, så ligger problem med svårighetsgrad Hög överst **(S8)**. Under dem kommer återkommande problem först, och därefter de äldsta.
- Givet att ett problem loggades på en tidigare avgång och inte är stängt, när en ny avgång börjar, så syns det fortfarande i listan och visar när det loggades.
- Givet att ett problem har stängts, när jag tittar i listan, så syns det inte där utan i arkivet.

### US-1.5 – Kommentera ett problem (Must)
Som **personal** vill jag **lägga till en kommentar på ett öppet problem**, t.ex. "tekniker kallad", så att **alla ser vad som har gjorts hittills**.

**Acceptanskriterier**
- Givet ett öppet problem på min arbetsplats, när jag skriver en kommentar och sparar, så syns den i historiken med mitt namn och tiden.
- Givet en tom kommentar, när jag sparar, så sparas inget.

### US-1.6 – Stänga ett problem med en kommentar (Must)
Som **skiftledare (Anton)** vill jag **stänga ett problem som Åtgärdad eller Kan inte åtgärdas ombord och skriva vad som gjordes** så att **nästa person som ser samma fel vet vad som har provats** **(KF-1, KF-5)**.

**Acceptanskriterier**
- Givet ett öppet problem på min arbetsplats, när jag skriver "Bytte låscylinder" och väljer "Åtgärdad", så får problemet statusen Åtgärdad, kommentaren sparas i historiken och problemet arkiveras.
- Givet att problemet inte går att lösa ombord, när jag väljer "Kan inte åtgärdas ombord" med en kommentar, så arkiveras det med den statusen och syns för ruttansvarig.
- Givet att kommentaren är tom, när jag försöker stänga, så nekas det och jag ombeds skriva vad som gjordes.
- Givet att någon annan har ändrat problemet under tiden, när jag stänger, så ser jag den senaste versionen och får försöka igen.

### US-1.7 – Logga problem i terminalen (Must)
Som **personal i hamnen (Omar)** vill jag **logga problem på terminalen och inte på en avgång** så att **problem i terminalen, t.ex. en felvänd skylt, också följs upp** **(KF-3)**.

**Acceptanskriterier**
- Givet att jag arbetar i Terminal Göteborg, när jag loggar ett problem, så kopplas det till terminalen och inte till någon avgång.
- Givet att jag arbetar i terminalen, när jag öppnar startvyn, så ser jag bara terminalens problem och inte fartygens.

### US-1.8 – Rätta mitt eget problem samma skift (Should)
Som **servicevärd ombord (Ida)** vill jag **rätta ett problem som jag själv har loggat, så länge skiftet pågår** så att **ett fel hyttnummer eller en fel svårighetsgrad inte blir kvar och lurar nästa skift** **(S6)**.

**Acceptanskriterier**
- Givet att jag loggade ett problem under det skift som pågår, när jag ändrar kategori, plats, svårighetsgrad eller beskrivning och sparar, så visas de nya uppgifterna, och historiken visar att jag rättade, när, och vad som stod förut.
- Givet att jag är skiftledare på arbetsplatsen, när jag rättar ett öppet problem, så går det oavsett vem som loggade det och under vilket skift.
- Givet att jag rättar kategorin eller platsen, när ändringen sparas, så räknas det om ifall problemet är återkommande.
- Givet att jag tömmer kategori, plats, svårighetsgrad eller beskrivning, när jag sparar, så sparas inget och jag ser vad som saknas.
- Givet att problemet är stängt, när jag öppnar det, så finns ingen möjlighet att rätta det.

---

## Epic 2: Överlämning mellan skift
Ett skift är en avgång: skiftet börjar när avgången går och slutar när den kommer fram. På fartyget är det avgången som pågår, och i terminalen den avgång som terminalen betjänar. Det bygger på kundens svar den 7 december, så som läraren återgav det i återkopplingen på Del A.

### US-2.1 – Lämna över mitt skift (Must)
Som **skiftledare** vill jag **lämna över alla öppna problem och en kommentar till nästa skift** så att **inget olöst problem försvinner vid skiftbytet** **(KF-7)**.

**Acceptanskriterier**
- Givet att jag har ett pågående skift, när jag öppnar "Överlämning", så ser jag alla öppna problem på min arbetsplats, och inget av dem kan väljas bort.
- Givet att jag skriver en kommentar och väljer "Lämna över", så sparas överlämningen med tiden och mitt namn, och nästa skiftledare ser den när hen loggar in.
- Givet att det inte finns några öppna problem, när jag lämnar över, så går det med bara en kommentar.

### US-2.2 – Kvittera en överlämning (Must)
Som **mottagande skiftledare** vill jag **kvittera att jag har läst överlämningen** så att **den som lämnade över vet att informationen har kommit fram**.

**Acceptanskriterier**
- Givet en okvitterad överlämning till mig, när jag väljer "Kvittera", så sparas vem som kvitterade och när.
- Givet att överlämningen är kvitterad, när den som lämnade över tittar, så ser hen namnet och tiden för kvitteringen.

### US-2.3 – Få en påminnelse om en okvitterad överlämning (Could)
Som **mottagande skiftledare** vill jag **bli påmind om en överlämning som jag inte har kvitterat** så att **jag inte missar den**.

**Acceptanskriterier**
- Givet en överlämning som inte är kvitterad efter 30 minuter, när jag är inloggad, så ser jag en påminnelse.

---

## Epic 3: Återkommande problem och arkiv

### US-3.1 – Se att ett problem är återkommande (Should)
Som **ruttansvarig (Sara)** vill jag **att ett problem markeras som återkommande när samma kategori och plats loggas igen inom 30 dagar** så att **jag kan beställa en riktig lagning** **(KF-6)**.

**Acceptanskriterier**
- Givet att "Hytt 7312" i kategorin "Hytt" på M/S Nordvåg stängdes för 12 dagar sedan, när samma kategori och plats loggas igen, så markeras det nya problemet som återkommande.
- Givet att det förra problemet stängdes för 40 dagar sedan, när samma kategori och plats loggas igen, så markeras det inte som återkommande.
- Givet ett återkommande problem, när personalen öppnar det, så ser de hur många gånger det har loggats och kan gå till de tidigare problemen i arkivet.

### US-3.2 – Se de fem vanligaste återkommande problemen per fartyg (Should)
Som **ruttansvarig (Sara)** vill jag **se de fem vanligaste återkommande problemen per fartyg de senaste 30 dagarna** så att **jag kan beställa en riktig lagning på det fartyg där samma fel kommer tillbaka** **(S4)**.

**Acceptanskriterier**
- Givet att jag är inloggad som ruttansvarig för Göteborg–Frederikshavn, när jag öppnar mönstervyn, så ser jag för varje fartyg på rutten en egen lista med de fem vanligaste återkommande problemen de senaste 30 dagarna, det vanligaste först, med hur många gånger varje har loggats.
- Givet att ett fartyg har fler än fem återkommande problem under perioden, när listan visas, så visas bara de fem vanligaste. Har fartyget inga, så står det att det inte finns några återkommande problem.
- Givet att rutten har en terminal, när mönstervyn visas, så har terminalen en egen lista på samma sätt som fartygen.
- Givet mönstervyn, när den visas, så ser jag också antal problem per kategori under perioden.
- Givet att jag väljer arbetsplatsen "Terminal Göteborg", så ser jag bara terminalens lista och terminalens antal per kategori.
- Givet att det inte finns några problem under perioden, så ser jag ett tomt läge med förslag på en längre period.

### US-3.3 – Söka bland stängda problem (Should)
Som **skiftledare** vill jag **söka bland stängda problem minst ett år bakåt** så att **jag ser vad som gjordes förra gången samma sak hände** **(KF-4)**.

**Acceptanskriterier**
- Givet att jag söker på "hytt 7312", när resultatet visas, så ser jag alla stängda problem på den platsen på min arbetsplats, med status och vad som gjordes.
- Givet ett problem som stängdes för 11 månader sedan, när jag söker med perioden "Senaste året", så finns det med i träffarna.
- Givet att ingen sökning matchar, så ser jag "Inga träffar" och ett förslag på en bredare sökning.

---

## Epic 4: Meddelanden till passagerare

### US-4.1 – Skicka ett meddelande till passagerarna (Could)
Som **skiftledare** vill jag **skicka ett kort meddelande till passagerarna på min avgång** så att **de får veta om t.ex. restaurangen stänger tidigare** **(KF-1, KF-8)**.

**Acceptanskriterier**
- Givet att jag är skiftledare på ett fartyg med en pågående avgång, när jag skriver ett meddelande på högst 200 tecken och skickar, så visas det på avgångens publika sida.
- Givet att meddelandet är tomt eller längre än 200 tecken, när jag skickar, så sparas det inte och jag ser varför.

### US-4.2 – Läsa meddelanden för min avgång (Could)
Som **passagerare** vill jag **läsa meddelanden för min avgång utan att logga in** så att **jag får rätt information ombord** **(KF-8)**.

**Acceptanskriterier**
- Givet att jag öppnar avgångens sida, t.ex. via en QR-kod ombord, så ser jag aktiva meddelanden, nyast först, utan att logga in.
- Givet att ett meddelande har gått ut, när jag laddar om sidan, så visas det inte längre.
- Givet att det inte finns några meddelanden, så ser jag att det inte finns något nytt.

### US-4.3 – Ta bort ett meddelande (Could)
Som **skiftledare** vill jag **ta bort ett meddelande som inte längre stämmer** så att **passagerarna inte får fel information**.

**Acceptanskriterier**
- Givet ett publicerat meddelande på min avgång, när jag väljer "Ta bort", så försvinner det från den publika sidan.

---

## Epic 5: Inloggning och behörighet

### US-5.1 – Logga in med min egen inloggning (Must)
Som **anställd** vill jag **logga in med mitt anställningsnummer och lösenord** så att **det syns vem som har gjort vad** **(KF-2)**.

**Acceptanskriterier**
- Givet ett giltigt konto, när jag loggar in, så kommer jag till startvyn för min roll och arbetsplats.
- Givet fel anställningsnummer eller lösenord, när jag loggar in, så ser jag "Fel anställningsnummer eller lösenord" utan att få veta vilket av dem som var fel.

### US-5.2 – Bara se min egen arbetsplats (Must)
Som **driftchef (Robin)** vill jag **att besättningen bara ser sitt fartyg och hamnpersonalen bara sin terminal** så att **listorna är korta och rätt för var och en** **(KF-3)**.

**Acceptanskriterier**
- Givet att jag arbetar på M/S Nordvåg, när jag öppnar startvyn eller arkivet, så ser jag bara problem på M/S Nordvåg.
- Givet att jag är ruttansvarig, så ser jag alla arbetsplatser på mina rutter men kan inte ändra något.

---

## Missbruksberättelser
Missbruksberättelserna beskriver vad systemet ska neka. Varje kontroll görs i API:t och inte bara i appen, eftersom någon kan skicka anrop direkt utan att använda appen.

| ID | Missbruksberättelse | Use case | Vy | Issue |
|---|---|---|---|---|
| MB-1 | Personal försöker stänga ett problem | UC-2 | V4 | [#24](https://github.com/b1-loop/del-B/issues/24) |
| MB-2 | Någon försöker radera ett problem | UC-2 | V4, V9 | [#25](https://github.com/b1-loop/del-B/issues/25) |
| MB-3 | Läsa eller ändra problem på en annan arbetsplats | UC-1 | V2, V4 | [#26](https://github.com/b1-loop/del-B/issues/26) |
| MB-4 | Utomstående försöker läsa interna problem via passagerarsidan | UC-7 | V8 | [#27](https://github.com/b1-loop/del-B/issues/27) |
| MB-5 | Fel person eller fel innehåll i ett passagerarmeddelande | UC-6 | V7, V8 | [#28](https://github.com/b1-loop/del-B/issues/28) |
| MB-6 | Gissa lösenord | UC-0 | V1 | [#29](https://github.com/b1-loop/del-B/issues/29) |
| MB-7 | Ändra någon annans problem, eller sitt eget i efterhand | UC-9 | V4, V4b | [#93](https://github.com/b1-loop/del-B/issues/93) |

### MB-1 – Personal försöker stänga ett problem
Som **anställd med rollen Personal** vill jag **stänga ett problem själv** fast bara skiftledaren får göra det **(KF-1)**.

**Ska nekas**
- Givet att jag är inloggad som Personal, när jag skickar `POST /api/issues/{id}/close` direkt till API:t, så nekas anropet med 403, och problemet är fortfarande öppet.
- Givet att jag är inloggad som Personal, när jag öppnar ett problem, så visas inga knappar för att stänga det.

### MB-2 – Någon försöker radera ett problem
Som **anställd som vill dölja ett fel** vill jag **radera ett problem** så att **det inte syns att det har hänt** **(KF-4)**.

**Ska nekas**
- Givet vilken roll som helst, när jag skickar `DELETE /api/issues/{id}`, så nekas anropet, eftersom det inte finns någon sådan endpoint, och problemet finns kvar.
- Givet ett stängt problem, när jag försöker ändra dess historik, så nekas det. Historiken går bara att lägga till i, aldrig att ändra eller ta bort.

### MB-3 – Läsa eller ändra problem på en annan arbetsplats
Som **inloggad anställd på M/S Nordvåg** vill jag **byta id i adressen eller anropet** för att **läsa eller kommentera problem i Terminal Göteborg eller på ett annat fartyg** **(KF-3)**.

**Ska nekas**
- Givet att jag arbetar på M/S Nordvåg, när jag anropar `GET /api/issues/{id}` för ett problem i terminalen, så nekas anropet med 403.
- Givet samma sak, när jag försöker kommentera eller logga ett problem på en annan arbetsplats, så nekas det med 403 och inget sparas.

### MB-4 – Utomstående försöker läsa interna problem via passagerarsidan
Som **utomstående utan inloggning** vill jag **gissa adresser och koder på den publika sidan** för att **läsa interna problem eller namn på personalen**.

**Ska nekas**
- Givet att jag inte är inloggad, när jag anropar någon endpoint utom `/api/public/...`, så nekas anropet med 401.
- Givet den publika sidan för en avgång, när svaret skickas, så innehåller det bara meddelandetexten och tiden, aldrig problem eller namn på personal.
- Givet en kod som inte finns, när jag anropar den publika sidan, så ser jag bara "Avgången hittades inte".

### MB-5 – Fel person eller fel innehåll i ett passagerarmeddelande
Som **anställd utan rätt roll** vill jag **skicka ett meddelande till alla passagerare**, eller lägga in kod i meddelandet som körs i passagerarnas webbläsare.

**Ska nekas**
- Givet att jag är inloggad som Personal, när jag skickar `POST /api/departures/{id}/messages`, så nekas anropet med 403 **(KF-1)**.
- Givet att en skiftledare skickar text som innehåller `<script>`, när meddelandet visas på den publika sidan, så visas det som vanlig text och körs aldrig.
- Givet ett meddelande med fler än 200 tecken, när det skickas direkt till API:t, så nekas det med 400 **(KF-8)**.

### MB-6 – Gissa lösenord
Som **utomstående** vill jag **prova många lösenord** för att **komma in på en anställds konto**.

**Ska nekas**
- Givet fem misslyckade inloggningar på samma konto inom 15 minuter, när jag försöker igen, så låses kontot tillfälligt.
- Givet ett misslyckat försök, när felet visas, så avslöjar det inte om anställningsnumret finns.

### MB-7 – Ändra någon annans problem, eller sitt eget i efterhand
Som **anställd med rollen Personal** vill jag **ändra ett problem som en kollega har loggat, eller mitt eget efter att skiftet är slut** för att **få det att se ut som att något annat rapporterades** **(S6)**.

**Ska nekas**
- Givet att en kollega loggade problemet, när jag skickar `PUT /api/issues/{id}` direkt till API:t, så nekas anropet med 403, och inget ändras.
- Givet att jag loggade problemet under ett tidigare skift, när jag försöker rätta det, så nekas anropet med 403.
- Givet ett stängt problem, när någon försöker rätta det, också skiftledaren, så nekas anropet och problemet är oförändrat.
- Givet ett problem på en annan arbetsplats, eller att jag är ruttansvarig, när jag försöker rätta det, så nekas anropet med 403.
- Givet en rättning som går igenom, när den sparas, så står det som stod förut kvar i historiken. Det går inte att rätta utan spår.
