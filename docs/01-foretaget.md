# 01 – Företaget: Stena Line

> Fiktivt case inspirerat av Stena Line, byggt på offentlig information. Företaget har inte beställt något, och personerna nedan är påhittade.

## Företaget med egna ord
Stena Line är ett stort, familjeägt färjerederi som grundades 1962 och har huvudkontor i Göteborg. De kör ett tjugotal rutter i norra Europa med både passagerare och frakt. Kunderna bokar och hanterar sina resor digitalt, bland annat i appen Mina Resor.

Ombord och i hamn jobbar många med olika roller: personal, skiftledare och ruttansvariga. För det här caset är det viktigaste att reda ut vem som ska göra vad i plattformen vi bygger.

### Källor
- [Stena Line: om företaget](https://stenaline.com/about-us/our-company/)
- [Shippax: Stena Line lanserar ny bokningsapp](https://www.shippax.com/en/news/stena-line-launches-new-booking-app-to-improve-customer-experience.aspx)
- [Jobbannons: Fullstack Developer – Check-in & Boarding](https://vakanser.se/jobb/fullstack+developer+-+check-in+o+boarding/)

## Intressenter
| Intressent | Intresse / vad de vill ha ut | Påverkan |
|---|---|---|
| Personal ombord och i hamn | Ett enkelt sätt att logga problem i mobilen och veta vad som redan är känt | Hög, de använder systemet mest |
| Skiftledare | Kunna lämna över öppna problem till nästa skift | Hög |
| Ruttansvarig | Se vilka problem som återkommer över tid | Medel |
| Driftchef ombordservice (Robin, kunden) | Färre återkommande problem och nöjdare passagerare | Hög, beställer och prioriterar |
| Ledningen | Bättre service och en överblick över hur det går | Medel |
| Passagerare | Få korrekt information, t.ex. om restaurangen stänger tidigare | Låg, de använder inte systemet direkt |

## Personas
### Persona 1 – Ida, 23, servicevärd ombord (personal)
- **Roll:** Personal ombord. Möter passagerarna direkt.
- **Mål:** Kunna svara passagerarna och se till att fel blir åtgärdade.
- **Frustrationer:** Får för många frågor och felanmälningar som hon inte kan svara på, eftersom hon inte vet vad som redan är känt eller på gång.
- **Citat:** "Jag vet inte om någon redan har anmält det här."

### Persona 2 – Anton, 31, skiftledare
- **Roll:** Skiftledare. Ansvarar för sitt skift och för överlämningen till nästa.
- **Mål:** Att inget faller mellan stolarna vid skiftbytet.
- **Frustrationer:** Det är svårt att dokumentera allt. Idag sker det med papper och penna eller muntligt, och information försvinner.
- **Citat:** "Det jag sa vid överlämningen är borta när nästa skift går på."

### Persona 3 – Sara, 44, ruttansvarig
- **Roll:** Ruttansvarig för Göteborg–Frederikshavn. Jobbar mest i land och följer upp hur det går över tid.
- **Mål:** Se vilka problem som återkommer och få dem åtgärdade på riktigt, inte bara för stunden.
- **Frustrationer:** Får bara höra om problemen i efterhand och i lösa ord. Hon kan inte se om samma fel har hänt tio gånger eller en gång.
- **Citat:** "Jag vill veta vad som händer om och om igen, inte bara vad som hände igår."

## Antaganden och vad kunden bekräftade
| Antagande | Kundens svar |
|---|---|
| All personal har en egen telefon som de kan använda i jobbet | **Bekräftat:** alla har en egen jobbtelefon och en egen inloggning (kundfråga 2). |
| Passagerare loggar inte in, utan läser bara meddelanden | **Bekräftat:** en publik sida per avgång utan inloggning (kundfråga 8). |
| Oklart om systemet måste fungera utan uppkoppling ute till sjöss | **Inte i första versionen:** vi utgår från att det finns uppkoppling (kundfråga 10). |

## Problemet i en mening
Det finns inget system som samlar och sammanfattar serviceproblemen ombord, så informationen försvinner vid skiftbyten och samma problem kommer tillbaka resa efter resa.

## Scope
### Med
- Logga service- och komfortproblem på ett fartyg eller i en terminal
- Stänga problem och söka fram dem i arkivet
- Lämna över öppna problem mellan skift
- Se problem som återkommer över tid
- Korta meddelanden till passagerare, t.ex. att restaurangen stänger tidigare

### Inte med
- Säkerhetsrapportering till sjöss (strikt reglerad och utanför uppdraget). Appen hänvisar till den vanliga säkerhetsrapporteringen.
- Offline-stöd i första versionen
- Koppling till bokningssystemet eller Mina Resor
