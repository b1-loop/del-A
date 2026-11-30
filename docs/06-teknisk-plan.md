# 06 – Teknisk plan

Utkast. Det som bygger på antaganden är markerat med **(KF-n)**, vilket betyder att kundfråga n kan ändra det.

## Domänmodell / ER-diagram
```mermaid
erDiagram
  ROUTE ||--o{ DEPARTURE : har
  SHIP ||--o{ DEPARTURE : kör
  DEPARTURE ||--o{ ISSUE : "loggas på"
  DEPARTURE ||--o{ PASSENGER_MESSAGE : "visas för"
  DEPARTURE ||--o{ SHIFT : "bemannas av"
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
    string passwordHash
  }
  ROUTE {
    int id PK
    string name "t.ex. Göteborg–Kiel"
  }
  SHIP {
    int id PK
    string name
  }
  DEPARTURE {
    int id PK
    int routeId FK
    int shipId FK
    string publicCode UK "kort kod för passagerarsidan"
    datetime departsAt
    datetime arrivesAt
  }
  SHIFT {
    int id PK
    int departureId FK
    int shiftLeaderId FK
    datetime startsAt
    datetime endsAt
  }
  CATEGORY {
    int id PK
    string name "Hytt, Butik, Skyltning ..."
  }
  ISSUE {
    int id PK
    int departureId FK
    int categoryId FK
    int createdById FK
    string location "t.ex. Hytt 7214"
    string description
    string status "EjAtgardat | Pagar | Oklart | Atgardat"
    string recurrenceKey "kategori + plats, för att hitta återkommande"
    datetime createdAt
    datetime updatedAt
    int version "för samtidiga ändringar"
  }
  ISSUE_EVENT {
    int id PK
    int issueId FK
    int userId FK
    string type "Skapad | Status | Kommentar"
    string fromStatus
    string toStatus
    string comment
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
    string text "max 160 tecken"
    datetime visibleUntil
    datetime createdAt
    bool removed
  }
```

**Designval**
- **Historik med `ISSUE_EVENT`:** varje ändring sparas som en händelse. Då går det att se vem som gjorde vad och när, och inget skrivs över.
- **Återkommande problem med `recurrenceKey`:** kategori och plats ihop, t.ex. `hytt:7214`. Det är enkelt att räkna på över tid. Vad som räknas som samma problem bestäms av kundfråga 6. Förslag på åtgärder kan sedan byggas på tidigare `ISSUE_EVENT` med samma nyckel.
- **Samtidiga ändringar med `version`:** om två personer ändrar samma problem samtidigt nekas den andra ändringen, och användaren får se den senaste versionen (UC-2, felflöde 4a).

## Arkitekturskiss
```mermaid
flowchart LR
  subgraph Klient
    PWA["React-app (PWA)<br/>personal, mobil"]
    PAX["Meddelandesida<br/>passagerare, publik"]
  end
  subgraph Server
    API["ASP.NET Core Web API<br/>JWT, rollbaserad behörighet"]
    DB[("SQL Server<br/>EF Core")]
  end
  CACHE["Lokal kö i webbläsaren<br/>(IndexedDB)"]

  PWA <-- HTTPS / JSON --> API
  PAX -- "GET, endast läsning" --> API
  PWA <--> CACHE
  API <--> DB
```

| Del | Val | Varför |
|---|---|---|
| Frontend | React + TypeScript, byggd som PWA | Fungerar i personalens egna telefoner utan appbutik **(KF-2)**. En PWA kan spara loggade problem lokalt när det inte finns uppkoppling **(KF-10)**. |
| Backend | ASP.NET Core Web API (.NET) | Samma stack som företaget använder. Det finns ett inbyggt stöd för roller och JWT. |
| Databas | SQL Server med Entity Framework Core | Relationsdata, som avgång, problem och historik, passar bra i en relationsdatabas. |
| Inloggning | Anställningsnummer och lösenord, sedan JWT med roll | Enkelt i Del B. I verkligheten skulle företagets befintliga inloggning användas. |
| Passagerarvy | Publik sida per avgång, endast läsning | Ingen inloggning behövs om passagerare bara läser **(KF-8)**. |

## API-endpoints
| Metod | Endpoint | Beskrivning | Roller |
|---|---|---|---|
| POST | `/api/auth/login` | Logga in, returnerar JWT | Alla anställda |
| GET | `/api/departures/current` | Mina pågående avgångar | Personal, Skiftledare |
| GET | `/api/departures/{id}/issues?status=` | Problem på en avgång | Personal, Skiftledare, Ruttansvarig (egen rutt) |
| POST | `/api/departures/{id}/issues` | Logga nytt problem | Personal, Skiftledare |
| GET | `/api/issues/{id}` | Ett problem med historik | Personal, Skiftledare, Ruttansvarig |
| PATCH | `/api/issues/{id}/status` | Ändra status, med krav på kommentar vid "Åtgärdat" | Personal, Skiftledare |
| POST | `/api/issues/{id}/comments` | Lägg till kommentar | Personal, Skiftledare |
| POST | `/api/shifts/{id}/handover` | Lämna över skift | Skiftledare |
| GET | `/api/handovers/pending` | Överlämningar som väntar på mig | Skiftledare |
| POST | `/api/handovers/{id}/acknowledge` | Kvittera överlämning | Skiftledare |
| GET | `/api/routes/{id}/patterns?from=&to=` | Antal per kategori och de mest återkommande problemen | Ruttansvarig |
| POST | `/api/departures/{id}/messages` | Skicka passagerarmeddelande | Skiftledare |
| DELETE | `/api/messages/{id}` | Ta bort ett meddelande | Skiftledare |
| GET | `/api/public/departures/{publicCode}/messages` | Aktiva meddelanden, publik | Alla, utan inloggning |
| GET | `/api/categories` | Lista kategorier | Alla anställda |

## Behörighetsmatris
**Ja** betyder tillåtet, **Egen** betyder bara för egen avgång, eget skift eller egen rutt, och **–** betyder nekat. Matrisen bygger på antaganden tills kunden har svarat på kundfråga 1. Om problem i terminalen loggas utan avgång (kundfråga 3) behöver ISSUE kunna kopplas till en terminal i stället.

| Åtgärd / data | Personal | Skiftledare | Ruttansvarig | Passagerare |
|---|---|---|---|---|
| Se problem på avgång | Egen | Egen | Egen rutt | – |
| Logga problem | Egen | Egen | – | – |
| Ändra status / kommentera | Egen | Egen | – | – |
| Se vem som loggade | Ja | Ja | Ja | – |
| Lämna över skift | – | Eget skift | – | – |
| Kvittera överlämning | – | Ja, till sig själv | – | – |
| Se återkommande problem | – | Egen rutt | Egen rutt | – |
| Skicka / ta bort passagerarmeddelande | – **(KF-1)** | Egen avgång | – | – |
| Läsa passagerarmeddelanden | Ja | Ja | Ja | Egen avgång |
| Radera problem | – | – | – | – |

**Data per roll**
- **Personal:** problem, historik och meddelanden för de avgångar de jobbar på.
- **Skiftledare:** samma som personalen, plus överlämningar för sina skift.
- **Ruttansvarig:** alla problem och mönster för sina rutter, men bara att läsa.
- **Passagerare:** bara aktiva meddelanden för sin avgång. Inga problem och inga namn på personal.
- **Ingen kan radera ett problem.** Problem stängs med status, så att historiken finns kvar.

## Mätvärden
| # | Mätvärde | Varför det visar att lösningen hjälper | Hur det mäts |
|---|---|---|---|
| 1 | **Andel återkommande problem per rutt och månad** | Robins största problem är att samma fel kommer tillbaka resa efter resa. Om andelen sjunker åtgärdas problemen på riktigt. | Antal problem med en `recurrenceKey` som har förekommit tidigare, delat med alla problem, per månad. Mål: minska jämfört med de första fyra veckorna. |
| 2 | **Andel överlämningar som kvitteras inom 30 minuter** | Visar att informationen faktiskt når nästa skift i stället för att försvinna. | `acknowledgedAt − handedOverAt` per `HANDOVER`. Mål: minst 90 %. |
