# Serviceloggen – logg för serviceproblem ombord och i hamn

> **Fiktivt case** inspirerat av Stena Line och byggt på offentlig information. Företaget har inte beställt något, och caset påstår inte att de har just det här problemet. Alla personer och all data är påhittade. Ingen logotyp används, och inga av företagets riktiga system har testats.

| | |
|---|---|
| **Klickbar prototyp** | https://b1-loop.github.io/del-A/docs/05-design/ |
| **GitHub Project** | https://github.com/users/b1-loop/projects/15 |
| **Del B – koden** | https://github.com/b1-loop/del-B |
| **Kund** | Nemanja (i rollen som Robin, driftchef ombordservice, fiktiv) |

## Uppdraget
> *"Vi vill ha ett enkelt sätt att logga problem per avgång, lämna över dem mellan skift och se vad som återkommer. Ibland vill vi också kunna säga något kort till passagerarna."*
> – Robin, driftchef ombordservice (fiktiv)

**Problemet i en mening:** Det finns inget system som samlar och sammanfattar serviceproblemen ombord, så informationen försvinner vid skiftbyten och samma problem kommer tillbaka resa efter resa.

**Lösningen:** Serviceloggen är en mobilanpassad webbapp där personalen loggar service- och komfortproblem på sitt fartyg eller i sin terminal. Skiftledaren stänger problem och lämnar över de öppna till nästa skift. Stängda problem arkiveras, och problem som kommer tillbaka inom 30 dagar markeras som återkommande så att den ruttansvariga ser dem. Skiftledaren kan också skicka korta meddelanden till passagerarna. Säkerhetsrapportering ingår inte, och appen hänvisar dit.

## Användare
| Roll | Persona | Gör i systemet |
|---|---|---|
| Personal ombord och i hamn | Ida, 23, servicevärd | Loggar och kommenterar problem på sin arbetsplats, söker i arkivet |
| Skiftledare | Anton, 31 | Allt som personalen gör, plus att stänga problem, lämna över skift och skicka passagerarmeddelanden |
| Ruttansvarig | Sara, 44 | Ser återkommande problem och arkivet för sin rutt, men ändrar inget |
| Passagerare | – | Läser meddelanden för sin avgång, utan inloggning |

## Del A – Förstå kunden
| Del | Innehåll |
|---|---|
| [01 – Företaget](docs/01-foretaget.md) | Företaget med egna ord, källor, intressenter, personas, problemet och scope |
| [02 – Kundfrågor](docs/02-kundfragor.md) | Tio kundfrågor, kundens svar, följdfrågor och vad varje svar ändrade |
| [03 – Use cases](docs/03-use-cases.md) | Use case-diagram och nio use cases (UC-0 till UC-8) med alternativa flöden och felflöden |
| [04 – User stories](docs/04-user-stories.md) | 19 user stories i fem epics med Givet/När/Så och MoSCoW, och sju missbruksberättelser |
| [05 – Design](docs/05-design/README.md) | Skisser, [wireframes för nio vyer och en undervy](docs/05-design/wireframes.md) och den klickbara prototypen |
| [06 – Teknisk plan](docs/06-teknisk-plan.md) | ER-diagram, arkitektur, API-endpoints, behörighetsmatris och mätvärden |
| [AI-logg](docs/ai-logg.md) | Vad AI användes till och vad jag själv ändrade och tog ställning till |
| [GitHub Project, skärmdumpar](docs/board/del-a/) | Skärmdumpar av varje vy i GitHub Project vid inlämningen av Del A |
| [GitHub Project, skärmdumpar efter rättningen](docs/board/del-b/) | Samma fyra vyer den 13 december 2026. Kolumnen Iteration syns i tabellvyerna, och Roadmap visar korten per vecka |

## Prototypen
Prototypen visar huvudflödet för varje roll. Välj en roll till vänster på sidan.

| Roll | Flöde |
|---|---|
| Personal ombord (Ida) | Logga in → Öppna problem på fartyget → Logga problem → Problemdetalj (kommentera) |
| Personal i terminalen (Omar) | Logga in → Öppna problem i terminalen → Logga problem |
| Skiftledare (Anton) | Logga in → Öppna problem → Problemdetalj (stäng) → Överlämning → Meddelande |
| Ruttansvarig (Sara) | Logga in → Återkommande problem → Problemdetalj → Arkiv |
| Passagerare | Meddelanden för min resa |

<img src="docs/05-design/bilder/v3-logga-problem.png" width="240" alt="Logga problem"> <img src="docs/05-design/bilder/v4-problemdetalj.png" width="240" alt="Problemdetalj"> <img src="docs/05-design/bilder/v6-aterkommande.png" width="240" alt="Återkommande problem">

Källkoden finns i [`docs/05-design/prototyp.html`](docs/05-design/prototyp.html). Efter en ändring genererar du om GitHub Pages-versionen så här:
```bash
python scripts/bygg-pages.py
```

## Planerad teknik (Del B)
| Del | Val |
|---|---|
| Frontend | React + TypeScript, mobilanpassad webbapp. Ingen offline-funktion i första versionen (kundfråga 10) |
| Backend | ASP.NET Core Web API med JWT och rollbaserad behörighet |
| Databas | SQL Server med Entity Framework Core |

Mer om tekniken finns i [06 – Teknisk plan](docs/06-teknisk-plan.md).

## Arbetssätt
- **GitHub Project:** fälten Status, Priority, Size, Typ, Role och Iteration. Fältet heter "Typ" eftersom GitHub reserverar namnet "Type". Varje kort hör till en iteration på en vecka (v49, v50 eller v51), och vyn Roadmap ritar korten efter den.
- **Epics:** fem epics. De och alla stories flyttades till repot [del-B](https://github.com/b1-loop/del-B/issues) när bygget började, och ligger kvar i samma GitHub Project. Varje user story och missbruksberättelse är en sub-issue till sin epic och har fälten Priority, Size, Role och Typ ifyllda.
- **Etiketter:** `story`, `security`, `use-case`, `design`, `docs`, `bug`, `frontend`, `backend`, `infra` och `epic`.
- **Milestones:**
  - *Del A – Förstå kunden* (6 dec)
  - *Del B – Bygg och leverera* (13 dec)
- **Branch och PR:** en branch och en PR per story. PR:en stänger sin issue med `Closes #nr`.

## Mappstruktur
```
docs/
├── 01-foretaget.md
├── 02-kundfragor.md
├── 03-use-cases.md
├── 04-user-stories.md
├── 05-design/
│   ├── README.md        skisser, wireframes och länk till prototypen
│   ├── wireframes.md    nio vyer och en undervy
│   ├── prototyp.html    källkod för den klickbara prototypen
│   ├── index.html       samma prototyp för GitHub Pages
│   └── bilder/          skärmdumpar av prototypen
├── 06-teknisk-plan.md
├── ai-logg.md
├── board/del-a/         skärmdumpar av GitHub Project vid inlämning av Del A
└── board/del-b/         samma vyer efter rättningen, med Iteration och Roadmap
scripts/
└── bygg-pages.py        bygger index.html från prototyp.html
```
