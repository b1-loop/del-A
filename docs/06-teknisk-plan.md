# 06 – Teknisk plan

Planen bygger på kundens svar i [02 – Kundfrågor](02-kundfragor.md). Hänvisningar som **(KF-n)** visar vilket svar ett beslut kommer från.

## Domänmodell / ER-diagram
```mermaid
erDiagram
  ROUTE ||--o{ WORKPLACE : "har"
  ROUTE ||--o{ DEPARTURE : har
  WORKPLACE ||--o{ DEPARTURE : "fartyget kör"
  WORKPLACE ||--o{ ISSUE : "problemet finns på"
  WORKPLACE ||--o{ SHIFT : "bemannas av"
  DEPARTURE ||--o{ SHIFT : "är skiftet för"
  WORKPLACE ||--o{ USER : "arbetsplats för"
  DEPARTURE |o--o{ ISSUE : "upptäcktes på"
  DEPARTURE ||--o{ PASSENGER_MESSAGE : "visas för"
  USER ||--o{ ISSUE : loggar
  USER ||--o{ ISSUE_EVENT : gör
  ISSUE ||--o{ ISSUE_EVENT : historik
  CATEGORY ||--o{ ISSUE : klassar
  SHIFT ||--o| HANDOVER : "lämnas över i"
  HANDOVER }o--o{ ISSUE : innehåller
  USER ||--o{ HANDOVER : "lämnar/kvitterar"
  USER ||--o{ PASSENGER_MESSAGE : skickar
  USER }o--o{ ROUTE : "ansvarar för"

  USER {
    int id PK
    string employeeNumber UK
    string name
    string role "Personal | Skiftledare | Ruttansvarig | Admin"
    int workplaceId FK "null för Ruttansvarig och Admin"
    string passwordHash
  }
  ROUTE {
    int id PK
    string name "t.ex. Göteborg–Frederikshavn"
  }
  WORKPLACE {
    int id PK
    int routeId FK
    string type "Fartyg | Terminal"
    string name "t.ex. M/S Nordvåg, Terminal Göteborg"
  }
  DEPARTURE {
    int id PK
    int routeId FK
    int shipId FK "WORKPLACE av typen Fartyg"
    string publicCode UK "kort kod för passagerarsidan"
    datetime departsAt
    datetime arrivesAt
  }
  SHIFT {
    int id PK
    int departureId FK "skiftet är avgången"
    int workplaceId FK "fartyget, eller terminalen som betjänar avgången"
    int shiftLeaderId FK
  }
  CATEGORY {
    int id PK
    string name "Hytt, Butik, Skyltning ... aldrig Säkerhet"
  }
  ISSUE {
    int id PK
    int workplaceId FK "fartyget eller terminalen"
    int departureId FK "null för terminalen"
    int categoryId FK
    int createdById FK
    string location "fritext, t.ex. Hytt 7312"
    string description
    string severity "Lag | Medel | Hog"
    string status "Oppen | Atgardad | KanInteAtgardasOmbord"
    string recurrenceKey "arbetsplats + kategori + plats"
    bool isRecurring
    int closedById FK "null tills stängt"
    datetime closedAt "stängt = arkiverat"
    datetime createdAt
    int version "för samtidiga ändringar"
  }
  ISSUE_EVENT {
    int id PK
    int issueId FK
    int userId FK
    string type "Skapad | Kommentar | Rattad | Stangd"
    string toStatus
    string comment
    string previousValues "det som stod före en rättning"
    datetime at
  }
  HANDOVER {
    int id PK
    int fromShiftId FK
    int toShiftId FK
    int handedOverById FK
    int acknowledgedById FK "null tills kvitterad"
    string comment
    datetime handedOverAt
    datetime acknowledgedAt
  }
  PASSENGER_MESSAGE {
    int id PK
    int departureId FK
    int createdById FK
    string text "max 200 tecken"
    datetime visibleUntil
    datetime createdAt
    bool removed
  }
```

**Designval**
- **`WORKPLACE` för både fartyg och terminal:** problem i terminalen loggas på terminalen och inte på en avgång **(KF-3)**. Med en gemensam tabell kan problem, skift och användare kopplas till en arbetsplats på samma sätt, och behörigheten blir en enkel regel: man ser problemen på sin egen arbetsplats. Ett problem på ett fartyg sparar också avgången där det upptäcktes, men det hör till fartyget och följer med till nästa avgång tills det stängs.
- **Svårighetsgrad:** varje problem har Låg, Medel eller Hög **(S3)**. Fältet är obligatoriskt och har inget förval, så att värdet alltid är ett medvetet val. I listan över öppna problem ligger Hög överst **(S8)**. Medel och Låg sorteras inte sinsemellan: under Hög gäller den tidigare ordningen, återkommande först och sedan äldst.
- **Tre statusar:** Öppen, Åtgärdad och Kan inte åtgärdas ombord **(KF-5)**. Bara skiftledaren stänger ett problem, och kommentaren om vad som gjordes är obligatorisk **(KF-1, KF-5)**.
- **Stängt betyder arkiverat:** inget raderas. Ett stängt problem försvinner från listan över öppna problem men finns kvar och går att söka fram i minst ett år **(KF-4)**. Därför finns ingen DELETE-endpoint för problem.
- **Återkommande med `recurrenceKey`:** arbetsplats, kategori och plats ihop, t.ex. `nordvag:hytt:7312`. Platsen normaliseras: gemener och utan extra mellanslag. När ett nytt problem loggas och samma nyckel finns inom 30 dagar sätts `isRecurring` **(KF-6)**.
- **Mönster per fartyg:** ruttansvarig ser de fem vanligaste återkommande problemen per fartyg de senaste 30 dagarna **(S4)**, eftersom en lagning beställs för ett visst fartyg. En gemensam lista för rutten hade visat att något återkommer men inte var. Terminalen får en egen lista på samma sätt.
- **Dubblettvarning:** om det redan finns ett *öppet* problem med samma nyckel föreslår appen en kommentar på det i stället för ett nytt problem. Det är en annan regel än "återkommande", som gäller problem som redan har stängts.
- **Ett skift är en avgång:** `SHIFT` har inga egna start- och sluttider. Skiftet pekar på en avgång, och dess tid är avgångens tid. Ett fartyg har ett skift per avgång. Terminalen har inga egna avgångar, så dess skift hör till avgången som terminalen betjänar, och överlämningen fungerar då likadant på båda ställena. Förenklingen bygger på kundens svar den 7 december, så som läraren återgav det i återkopplingen på Del A. Hur terminalens skift ska kopplas är mitt eget antagande.
- **Rätta i stället för att radera:** den som loggade ett problem får rätta kategori, plats, svårighetsgrad och beskrivning så länge samma skift pågår, och skiftledaren får rätta alla öppna problem på sin arbetsplats **(S6)**. Varje rättning blir en händelse av typen `Rattad`, med det som stod förut i `previousValues`. Stängda problem rättas inte. Rättas kategorin eller platsen räknas `recurrenceKey` och `isRecurring` om.
- **Historik med `ISSUE_EVENT`:** varje ändring sparas som en händelse, så att det syns vem som gjorde vad och när.
- **Samtidiga ändringar med `version`:** om två personer ändrar samma problem samtidigt nekas den andra ändringen (409), och användaren får se den senaste versionen.
- **Ingen kategori för säkerhet:** säkerhet loggas inte här **(KF-9)**. Kategorierna seedas utan "Säkerhet", och appen visar en hänvisning till säkerhetsrapporteringen vid kategorivalet.

## Arkitekturskiss
```mermaid
flowchart LR
  subgraph Klient
    WEB["React-app<br/>personal, mobil"]
    PAX["Meddelandesida<br/>passagerare, publik"]
  end
  subgraph Server
    API["ASP.NET Core Web API<br/>JWT, rollbaserad behörighet"]
    DB[("SQL Server<br/>EF Core")]
  end

  WEB <-- HTTPS / JSON --> API
  PAX -- "GET, endast läsning" --> API
  API <--> DB
```

| Del | Val | Varför |
|---|---|---|
| Frontend | React + TypeScript, mobilanpassad webbapp | All personal har en egen jobbtelefon, och att logga ett problem måste fungera i mobilen **(KF-2)**. En webbapp kräver ingen appbutik. |
| Uppkoppling | Ingen offline-funktion i första versionen | Kunden säger att vi kan utgå från uppkoppling **(KF-10)**. Det håller nere komplexiteten. Offline kan bli en senare version. |
| Backend | ASP.NET Core Web API (.NET) | Samma stack som företaget använder. Det finns inbyggt stöd för roller och JWT. |
| Databas | SQL Server med Entity Framework Core | Arbetsplats, problem och historik är relationsdata. |
| Inloggning | Anställningsnummer och lösenord, sedan JWT med roll och arbetsplats | Varje person har en egen inloggning **(KF-2)**. I verkligheten skulle företagets befintliga inloggning användas. |
| Passagerarvy | Publik sida per avgång, endast läsning | Ingen inloggning och ingen koppling till Mina Resor **(KF-8)**. |
| Seed-data | Rutt, arbetsplatser, avgångar, kategorier och testanvändare | Admin lägger in avgångar. Ingen koppling till bokningssystemet. |

## API-endpoints
Alla endpoints utom `/api/auth/login` och `/api/public/...` kräver en giltig JWT. "Egen arbetsplats" kontrolleras i API:t mot användarens `workplaceId`, inte bara i appen.

| Metod | Endpoint | Beskrivning | Roller |
|---|---|---|---|
| POST | `/api/auth/login` | Logga in, returnerar JWT med roll och arbetsplats | Alla anställda |
| GET | `/api/me/workplace` | Min arbetsplats och dess pågående avgång, om det är ett fartyg | Personal, Skiftledare |
| GET | `/api/workplaces/{id}/issues?status=Oppen` | Öppna problem på en arbetsplats: svårighetsgrad Hög först, därefter återkommande och äldst först | Personal, Skiftledare (egen arbetsplats), Ruttansvarig (egen rutt) |
| POST | `/api/workplaces/{id}/issues` | Logga nytt problem. Svarar med en dubblettvarning om samma problem redan är öppet | Personal, Skiftledare (egen arbetsplats) |
| GET | `/api/issues/{id}` | Ett problem med historik | Personal, Skiftledare (egen arbetsplats), Ruttansvarig (egen rutt) |
| POST | `/api/issues/{id}/comments` | Lägg till en kommentar | Personal, Skiftledare (egen arbetsplats) |
| PUT | `/api/issues/{id}` | Rätta kategori, plats, svårighetsgrad eller beskrivning på ett öppet problem. Det som stod förut sparas i historiken | Personal (eget problem, samma skift), Skiftledare (egen arbetsplats) |
| POST | `/api/issues/{id}/close` | Stäng som Åtgärdad eller Kan inte åtgärdas ombord, kommentar krävs | Skiftledare (egen arbetsplats) |
| GET | `/api/issues/search?q=&workplaceId=&from=&to=` | Sök bland stängda problem, minst ett år bakåt | Personal, Skiftledare (egen arbetsplats), Ruttansvarig (egen rutt) |
| POST | `/api/shifts/{id}/handover` | Lämna över skift | Skiftledare (eget skift) |
| GET | `/api/handovers/pending` | Överlämningar som väntar på mig | Skiftledare |
| POST | `/api/handovers/{id}/acknowledge` | Kvittera överlämning | Skiftledare (mottagare) |
| GET | `/api/routes/{id}/patterns?from=&to=&workplaceId=` | Antal per kategori, och för varje arbetsplats på rutten de fem vanligaste återkommande problemen under perioden. Utan `from` och `to` gäller de senaste 30 dagarna | Ruttansvarig (egen rutt) |
| POST | `/api/departures/{id}/messages` | Skicka passagerarmeddelande, max 200 tecken | Skiftledare (eget fartyg) |
| DELETE | `/api/messages/{id}` | Ta bort ett meddelande | Skiftledare (eget fartyg) |
| GET | `/api/public/departures/{publicCode}/messages` | Aktiva meddelanden, publik | Alla, utan inloggning |
| GET | `/api/categories` | Lista kategorier | Alla anställda |
| POST | `/api/admin/departures` | Lägg in avgångar | Admin |

**Svarskoder:** `401` utan giltig inloggning, `403` vid fel roll eller fel arbetsplats, `400` vid valideringsfel (t.ex. ett problem utan svårighetsgrad, stängning utan kommentar eller ett meddelande över 200 tecken), `409` vid en samtidig ändring.

## Behörighetsmatris
**Ja** betyder tillåtet, **Egen** betyder bara för egen arbetsplats, eget skift eller egen rutt, och **–** betyder nekat.

| Åtgärd / data | Personal | Skiftledare | Ruttansvarig | Admin | Passagerare |
|---|---|---|---|---|---|
| Se öppna problem | Egen arbetsplats | Egen arbetsplats | Egen rutt | – | – |
| Logga problem | Egen arbetsplats | Egen arbetsplats | – | – | – |
| Kommentera problem | Egen arbetsplats | Egen arbetsplats | – | – | – |
| Rätta ett öppet problem | Eget problem, samma skift **(S6)** | Egen arbetsplats | – | – | – |
| Stänga problem (Åtgärdad / Kan inte åtgärdas ombord) | – **(KF-1)** | Egen arbetsplats | – | – | – |
| Söka i arkivet | Egen arbetsplats | Egen arbetsplats | Egen rutt | – | – |
| Radera problem | – | – | – | – | – |
| Lämna över skift | – | Eget skift | – | – | – |
| Kvittera överlämning | – | Ja, till sig själv | – | – | – |
| Se återkommande problem och mönster | – | – | Egen rutt | – | – |
| Skicka / ta bort passagerarmeddelande | – **(KF-1)** | Eget fartyg | – | – | – |
| Läsa passagerarmeddelanden | Ja | Ja | Ja | – | Egen avgång |
| Lägga in avgångar och användare | – | – | – | Ja | – |

**Data per roll**
- **Personal:** problem, historik och arkiv för sin egen arbetsplats. Besättningen ser sitt fartyg och hamnpersonalen sin terminal **(KF-3)**. Personalen kan rätta sina egna problem under samma skift **(S6)**.
- **Skiftledare:** samma som personalen, plus stängning, överlämningar för sina skift och meddelanden för sitt fartyg.
- **Ruttansvarig:** alla problem, arkivet och mönster för sina rutter, men bara att läsa.
- **Admin:** avgångar och användare, men inga problem. Admin behövs för seed-data och är ingen persona.
- **Passagerare:** bara aktiva meddelanden för sin avgång. Inga problem och inga namn på personal.

## Mätvärden
| # | Mätvärde | Varför det visar att lösningen hjälper | Hur det mäts |
|---|---|---|---|
| 1 | **Andel återkommande problem per rutt och månad** | Robins största problem är att samma fel kommer tillbaka resa efter resa. Om andelen sjunker åtgärdas problemen på riktigt. | Antal problem med `isRecurring = true`, delat med alla problem, per månad. Mål: minska jämfört med de första fyra veckorna. |
| 2 | **Andel överlämningar som kvitteras inom 30 minuter** | Visar att informationen faktiskt når nästa skift i stället för att försvinna, vilket kunden prioriterar högst **(KF-7)**. | `acknowledgedAt − handedOverAt` per `HANDOVER`. Mål: minst 90 %. |
