# Serviceloggen – logg för serviceproblem per avgång

> **Fiktivt case** inspirerat av Stena Line och byggt på offentlig information. Företaget har inte beställt något, och caset påstår inte att de har just det här problemet. Alla personer och all data är påhittade. Ingen logotyp används, och inga av företagets riktiga system har testats.

| | |
|---|---|
| **Klickbar prototyp** | https://b1-loop.github.io/del-A/docs/05-design/ |
| **GitHub Project** | https://github.com/users/b1-loop/projects/15 |
| **Kund** | Nemanja (i rollen som Robin, driftchef ombordservice, fiktiv) |

## Uppdraget
> *"Vi vill ha ett enkelt sätt att logga problem per avgång, lämna över dem mellan skift och se vad som återkommer. Ibland vill vi också kunna säga något kort till passagerarna."*
> – Robin, driftchef ombordservice (fiktiv)

**Problemet i en mening:** Det finns inget system som samlar och sammanfattar serviceproblemen ombord, så informationen försvinner vid skiftbyten och samma problem kommer tillbaka resa efter resa.

**Lösningen:** Serviceloggen är en mobilanpassad webbapp där personalen loggar service- och komfortproblem per avgång, skiftledaren lämnar över öppna problem till nästa skift, den ruttansvariga ser mönster över tid, och passagerarna kan få korta meddelanden. Säkerhetsrapportering till sjöss ingår inte.

## Användare
| Roll | Persona | Gör i systemet |
|---|---|---|
| Personal ombord och i hamn | Ida, 23, servicevärd | Loggar problem och uppdaterar status |
| Skiftledare | Anton, 31 | Allt som personalen gör, plus överlämning och passagerarmeddelanden |
| Ruttansvarig | Sara, 44 | Ser återkommande problem per rutt |
| Passagerare | – | Läser meddelanden för sin avgång, utan inloggning |

## Del A – Förstå kunden
| Del | Innehåll |
|---|---|
| [01 – Företaget](docs/01-foretaget.md) | Företaget med egna ord, källor, intressenter, personas, problemet och scope |
| [02 – Kundfrågor](docs/02-kundfragor.md) | Tio kundfrågor, kundens svar och vad varje svar ändrade |
| [03 – Use cases](docs/03-use-cases.md) | Use case-diagram och åtta use cases (UC-0 till UC-7) med alternativa flöden och felflöden |
| [04 – User stories](docs/04-user-stories.md) | User stories med Givet/När/Så, MoSCoW-prioritering och missbruksberättelser |
| [05 – Design](docs/05-design/README.md) | Skisser, [wireframes för åtta vyer](docs/05-design/wireframes.md) och den klickbara prototypen |
| [06 – Teknisk plan](docs/06-teknisk-plan.md) | ER-diagram, arkitektur, API-endpoints, behörighetsmatris och mätvärden |
| [AI-logg](docs/ai-logg.md) | Vad AI användes till och vad jag själv ändrade och tog ställning till |
| [GitHub Project, skärmdumpar](docs/board/del-a/) | Skärmdumpar av varje vy i GitHub Project, en per inlämning |

## Prototypen
Prototypen visar huvudflödet för varje roll. Välj en roll till vänster på sidan.

| Roll | Flöde |
|---|---|
| Personal (Ida) | Logga in → Min avgång → Logga problem → Problemdetalj |
| Skiftledare (Anton) | Logga in → Min avgång → Problemdetalj → Överlämning → Meddelande |
| Ruttansvarig | Logga in → Återkommande problem → Problemdetalj |
| Passagerare | Meddelanden för min resa |

<img src="docs/05-design/bilder/v2-min-avgang.png" width="240" alt="Min avgång"> <img src="docs/05-design/bilder/v5-overlamning.png" width="240" alt="Överlämning"> <img src="docs/05-design/bilder/v6-aterkommande.png" width="240" alt="Återkommande problem">

Källkoden finns i [`docs/05-design/prototyp.html`](docs/05-design/prototyp.html). Efter en ändring genererar du om GitHub Pages-versionen så här:
```bash
python scripts/bygg-pages.py
```

## Planerad teknik (Del B)
| Del | Val |
|---|---|
| Frontend | React + TypeScript som PWA, så att appen fungerar i mobilen och utan uppkoppling |
| Backend | ASP.NET Core Web API med JWT och rollbaserad behörighet |
| Databas | SQL Server med Entity Framework Core |

Mer om tekniken finns i [06 – Teknisk plan](docs/06-teknisk-plan.md).

## Arbetssätt
- **GitHub Project:** fälten Status, Priority, Size, Typ, Role och Iteration. Fältet heter "Typ" eftersom GitHub reserverar namnet "Type".
- **Epics:** varje user story är en sub-issue till sin epic.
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
│   ├── wireframes.md    åtta vyer
│   ├── prototyp.html    källkod för den klickbara prototypen
│   ├── index.html       samma prototyp för GitHub Pages
│   └── bilder/          skärmdumpar av prototypen
├── 06-teknisk-plan.md
├── ai-logg.md
└── board/del-a/         skärmdumpar av GitHub Project vid inlämning av Del A
scripts/
└── bygg-pages.py        bygger index.html från prototyp.html
```
