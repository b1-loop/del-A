# AI-logg

| Datum | Vad AI användes till | Vad jag ändrade / tog ställning till |
|---|---|---|
| 2026-11-30 | Claude Code: skapade GitHub-repo och mallar för filerna i docs/ (bara rubriker, inget innehåll) | |
| 2026-11-30 | Claude Code: hjälpte till att formulera kundfrågorna utifrån mina idéer (roller, telefoner, passagerare, lagring, status, åtgärdsförslag, meddelanden, säkerhetsgräns, uppkoppling) | Idéerna och valet av vilka 10 frågor som skulle med var mina |
| 2026-11-30 | Claude Code: satte upp GitHub Project (fält, etiketter, milestones, epics och docs-issues) | Kolla och justera Priority, Size och Role |
| 2026-11-30 | Claude Code: skrev ihop 01-foretaget utifrån mina svar (personas Ida och Anton, intressenter, problemet, scope) | Personas, problemet och intressenterna var mina idéer. Fakta om företaget kommer från casebeskrivningen |
| 2026-11-30 | Claude Code: gjorde lo-fi wireframes (åtta vyer i text) och flöden per roll i 05-design | Granska vyerna och justera dem efter kundens svar |
| 2026-11-30 | Claude Code: byggde en klickbar HTML-prototyp av wireframes (prototyp.html) och publicerade den som länk | Klicka igenom flödena och kontrollera att de stämmer med min bild av lösningen |
| 2026-11-30 | Claude Code: publicerade prototypen med GitHub Pages | – |
| 2026-11-30 | Claude Code: tog skärmdumpar av prototypens åtta vyer och rättade två layoutbuggar i prototypen | – |
| 2026-11-30 | Claude Code: skrev utkast till use case-diagram och åtta use cases (UC-0 till UC-7) utifrån caset, mina personas och wireframes | Granska flödena och uppdatera dem efter kundens svar |
| 2026-11-30 | Claude Code: skrev utkast till teknisk plan (ER-diagram, arkitektur, API-endpoints, behörighetsmatris och två mätvärden) | Granska valen och uppdatera behörighetsmatrisen efter kundens svar på fråga 1 och 8 |
| 2026-11-30 | Claude Code: skrev en utförligare README och gick igenom repot (tog bort en felaktig fil, rättade två inkonsekvenser i den tekniska planen och flyttade issues till In progress) | – |
| 2026-11-30 | Claude Code: skrev persona 3 (Sara, ruttansvarig) utifrån casebeskrivningen och lade till en lista med antaganden i 01-foretaget. Antagandet om egna telefoner var mitt. | Persona 3 är skriven av AI. Den behöver granskas och göras till min egen |
| 2026-11-30 | Claude Code: skapade fyra vyer i GitHub Project via API, gjorde det publikt och tog skärmdumpar till docs/board/del-a | Gruppering, datumfält och automatiseringar måste göras i webben |
| 2026-11-30 | Claude Code: granskade kundfrågorna kritiskt (överlapp, ledande frågor, saknade ämnen) och föreslog ändringar | Jag valde att ta med alla ändringar: fråga 1, 3, 5, 6, 7 och 8 skrevs om, och hänvisningarna i övriga dokument uppdaterades |
| 2026-12-07 | Claude Code: kopplade kundens svar (S1–S10) till mina frågor, eftersom numreringen inte stämde, och föreslog vad varje svar ändrar och vilka följdfrågor som behövs | Kontrollera kopplingen, särskilt tolkningen av S8 som svar på fråga 9, och MoSCoW-förslaget i fråga 7 |
| 2026-12-07 | Claude Code: skrev ett förslag till uppföljande kommentar till kunden om obesvarade frågor | |
| 2026-12-07 | Claude Code: förde in kundens svar på följdfrågorna och vad de ändrar, och lade till en rättelse om att S1–S10 var svar till andra i klassen | Kunden påpekade att svaren jag citerade var till Klas och Pauline. Mitt eget svarsinlägg ska in och tabellen göras om |
| 2026-12-07 | Claude Code: gjorde om tabellen "Mina frågor" med kundens riktiga svar på mina frågor 1–10 och föreslog vad varje svar ändrar | Kontrollera kolumnen "Vad det ändrade", särskilt MoSCoW i fråga 7 och statusarna i fråga 5 |
| 2026-12-07 | Claude Code: uppdaterade use cases, teknisk plan, wireframes, prototyp och skärmdumpar efter kundens svar (arbetsplats fartyg/terminal, tre statusar, bara skiftledaren stänger, arkiv, återkommande inom 30 dagar, ingen säkerhetskategori, ingen offline) och testade prototypen automatiskt | Granska att varje ändring går att koppla till ett svar i 02. Designvalet WORKPLACE (en tabell för fartyg och terminal) var AI:s förslag |
| 2026-12-07 | Claude Code: skrev 18 user stories och 6 missbruksberättelser i 04 och skapade dem som issues (#13–#36) med fält och som sub-issues till epics, plus Epic 5 (#12) | Kontrollera MoSCoW, storlekar och acceptanskriterierna. Formuleringarna är AI:s, prioriteringen kommer från kundfråga 7 |
| 2026-12-07 | Claude Code: gjorde en digital skiss i handritad stil av huvudflödet (skiss-1-huvudflode.png) i stället för pappersskisser | Skissen är AI-gjord och inte ritad av mig. Det står också i 05-design |
| 2026-12-08 | Claude Code: skrev CLAUDE.md, instruktionerna som styr hur AI arbetar i Del B (en sak i taget, förklara all kod, kraven för G och VG, arbetsflöde i Git) | |
| 2026-12-08 | Claude Code: skapade repot del-B för koden, flyttade epics, stories och Del B-uppgifter dit och flyttade CLAUDE.md dit. Del A-uppgifterna (#5–#11) ligger kvar här | |
| 2026-12-11 | Claude Code: rättning 1 efter lärarens återkoppling. Bytte Göteborg–Kiel mot Göteborg–Frederikshavn i 01, 04, 06, wireframes och prototypen. I wireframes förkortades Göteborg till Gbg på tre rader och rubriken Mönster delades på två, för att rutorna skulle behålla sin bredd. Skärmbilderna är inte omtagna än | |
| 2026-12-13 | Claude Code: rättning 2 efter lärarens återkoppling. Förde in svårighetsgrad (Låg, Medel, Hög) i US-1.1, US-1.4, UC-1, UC-2, wireframes V2–V5, prototypen och datamodellen. AI lade fram två val och jag valde: fältet måste väljas utan förval, och Hög ligger överst med den gamla ordningen under. AI tog om de tio skärmbilderna ur prototypen. Första omgången blev i mörkt läge och togs om i ljust | |
