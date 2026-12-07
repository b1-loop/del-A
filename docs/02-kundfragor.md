# 02 – Kundfrågor

Frågor ställda till kunden (Nemanja) på Learnpoint. Svaren kom i samma tråd.

> **Rättelse:** Svaren S1–S10 nedan skrev kunden till andra i klassen (Klas och Pauline), inte till mig. Kundens svar på mina frågor är ett eget inlägg som följer min numrering 1–10. Det läggs in här och tabellen "Mina frågor" görs om efter det. S1–S10 får stå kvar som bakgrund, eftersom de beskriver samma case.

Först kopplade jag svaren S1–S10 (se tabellen längre ner) till mina frågor, eftersom jag trodde att de var svaren till mig. Det som inte besvarades är markerat och blir ett antagande eller en följdfråga.

## Mina frågor
| # | Fråga | Kundens svar | Vad det ändrade i lösningen |
|---|---|---|---|
| 1 | Vem får markera ett problem som åtgärdat, och vem får skicka meddelanden till passagerarna? | **Delvis (S6):** Den som skapade problemet får rätta det under samma skift. Skiftledaren får ändra. Ingen tar bort, man arkiverar. Vem som får skicka meddelanden besvarades inte. | Behörighetsmatrisen: personalen får bara ändra sina egna problem under sitt eget skift, och skiftledaren får ändra alla. Radera ersätts med **Arkivera**. Antagande: bara skiftledaren skickar meddelanden. |
| 2 | Har all personal en egen telefon som de får använda i jobbet, eller delar de enheter? | **Ej besvarad.** | Antagandet står kvar: mobilanpassad webbapp i personalens egna telefoner. Följdfråga på fredag. |
| 3 | Hur ska problem loggas som inte hör till en avgång, t.ex. en skylt i terminalen, och vem ska se dem? | **Delvis (S2, S5):** Ett olöst problem följer med **fartyget** till nästa avgång tills det är åtgärdat. Det finns bara en rutt, Göteborg–Frederikshavn. Problem i terminalen besvarades inte. | Datamodellen: ett problem kopplas till **fartyget** och till avgången där det upptäcktes. Öppna problem visas på varje ny avgång för fartyget. Problem i terminalen lämnas utanför Del B. |
| 4 | Hur länge ska ett loggat problem sparas, och ska gamla problem gå att söka fram? | **Delvis (S4, S6):** Inget tas bort, man arkiverar. Ruttansvarig tittar på de senaste 30 dagarna. | Problem raderas aldrig, bara arkiveras. Mönstervyn visar 30 dagar som standard. Antagande: allt sparas och arkiverade problem går att söka fram. |
| 5 | Vilka lägen kan ett problem ha, t.ex. åtgärdat, ej åtgärdat eller oklart, och måste man skriva vad som gjordes när det åtgärdas? | **Delvis (S3, S6):** Ett problem har kategori, plats (fritext), **svårighetsgrad** (Låg, Medel, Hög) och en kort beskrivning. Det kan arkiveras. | Nytt fält: **svårighetsgrad**. Ny status: **Arkiverad**. Kravet på kommentar vid "Åtgärdat" står kvar som antagande. |
| 6 | När räknas två problem som samma problem, och vad vill ni kunna göra när ett problem kommer tillbaka? | **Ja (S4, S9, S10):** Ruttansvarig vill se de fem vanligaste återkommande problemen per fartyg de senaste 30 dagarna, för att kunna beställa en riktig lagning. Hytter och skyltar kommer tillbaka oftast. Samma hytt ska inte anmälas tio gånger utan att någon gör något. | Mönstervyn visar **topp 5 per fartyg**, inte per kategori. Samma problem = samma fartyg + kategori + plats. När ett problem redan är öppet på samma plats varnar systemet för dubblett. |
| 7 | Vad är viktigast att systemet kan från start: logga problem, överlämning, se mönster eller meddelanden till passagerarna? | **Ja (S10, S1):** Att inget olöst problem försvinner vid skiftbytet, och att samma hytt inte anmäls tio gånger utan att någon gör något. | **Must:** logga problem, överlämning och dubblettvarning. **Should:** mönstervyn. **Could:** passagerarmeddelanden. |
| 8 | Var ska passagerarna se meddelandena, t.ex. i Mina Resor, på en skärm ombord eller som en notis i telefonen? | **Delvis (S7):** Ett meddelande hör till en avgång, inte till ett problem. Var det visas besvarades inte. | Meddelanden kopplas bara till avgång. Antagande: en publik sida per avgång, ingen koppling till Mina Resor. |
| 9 | Vad ska hända om någon loggar något som egentligen är en säkerhetsfråga? Ska systemet varna, stoppa eller hänvisa till säkerhetsrapporteringen? | **Delvis, min tolkning (S8):** Personalen frågar skiftledaren. Svårighetsgraden Hög ska därför synas tydligt överst. | Problem med svårighetsgrad Hög visas överst och tydligt markerade. Varningen om att säkerhetsfrågor inte hör hit står kvar. Följdfråga på fredag. |
| 10 | Måste systemet fungera när det inte finns internet ombord, t.ex. ute till sjöss, och vad händer med det som loggats under tiden? | **Ej besvarad.** | Offline-stöd flyttas till **Could** tills vidare. Följdfråga på fredag. |

## Alla svar i tråden
| # | Kundens svar | Påverkan |
|---|---|---|
| S1 | Överlämningen sker muntligt och på papperslappar. Det som tappas bort är det som inte hann åtgärdas: nästa skift vet inte om det. | Överlämningen ska bygga på alla olösta problem och inte på en fri text. |
| S2 | Ett olöst problem följer med fartyget till nästa avgång tills det är åtgärdat. Det ska synas överst för nästa skift. | Problem kopplas till fartyg. Olösta problem från tidigare avgångar visas överst. |
| S3 | Kategori, plats (fritext, t.ex. däck 7 eller hytt 7312), svårighetsgrad (Låg, Medel, Hög) och en kort beskrivning. | Formuläret och datamodellen får fältet svårighetsgrad. Plats är fritext. |
| S4 | Ruttansvarig vill se de fem vanligaste återkommande problemen per fartyg senaste 30 dagarna, för att kunna beställa en riktig lagning. | Mönstervyn: topp 5 per fartyg, 30 dagar. |
| S5 | Avgångarna kan läggas in i förväg av en admin eller seedas. Ingen koppling till vårt bokningssystem. En rutt räcker: Göteborg–Frederikshavn. | Avgångar seedas i Del B. Ingen integration. Rutten byts till Göteborg–Frederikshavn. |
| S6 | Den som skapade problemet får rätta det samma skift. Skiftledaren får ändra. Ingen tar bort, man arkiverar. | Behörighetsregler och missbruksberättelser. Radera blir Arkivera. |
| S7 | Nej. Ett meddelande hör till en avgång, inte till ett problem. | Meddelanden kopplas inte till problem. |
| S8 | Personalen frågar skiftledaren. Svårighetsgraden Hög ska därför synas tydligt överst. | Problem med svårighetsgrad Hög sorteras överst. |
| S9 | Ungefär 5–15 per avgång. Hytter och skyltar kommer tillbaka oftast. | Listan behöver ingen sidindelning. Kategorierna Hytt och Skyltning är viktigast. |
| S10 | Att inget olöst problem försvinner vid skiftbytet, och att samma hytt inte anmäls tio gånger utan att någon gör något. | Ger prioriteringen: överlämning och dubblettvarning är Must. |

## Följdfrågor till kunden
Flera av mina frågor blev bara delvis eller inte alls besvarade, eftersom svaren i tråden inte följde min numrering. Därför följde jag upp med den här kommentaren i tråden och på fredagens frågestund.

> Hej Nemanja!
>
> Tack för svaren, de hjälper mycket. Jag ser dock att svaren i tråden inte följer numreringen i mina frågor, så några av dem blev bara delvis eller inte alls besvarade. Här är det som fortfarande är oklart för mig:
>
> 1. **Telefoner (min fråga 2, obesvarad):** Har personalen egna telefoner som de får använda i jobbet, eller delar de enheter? Det avgör om varje person har sin egen inloggning och hur appen ska byggas.
> 2. **Uppkoppling (min fråga 10, obesvarad):** Måste systemet fungera utan uppkoppling ute till sjöss? Om ja behöver loggade problem sparas i telefonen och skickas senare.
> 3. **Meddelanden till passagerare (min fråga 1 och 8, delvis besvarade):** Ni svarade att ett meddelande hör till en avgång, men inte vem som får skicka det eller var passagerarna ser det. Är det bara skiftledaren? Och ska det synas t.ex. i Mina Resor eller på en skärm ombord?
> 4. **Problem i terminalen (min fråga 3, delvis besvarad):** Ni svarade att olösta problem följer fartyget. Hur ska problem loggas som inte hör till något fartyg, t.ex. en skylt i terminalen?
> 5. **Säkerhetsfrågor (min fråga 9, oklart besvarad):** Jag tolkar svaret "Personalen frågar skiftledaren" som att det gäller när någon är osäker på om något är en säkerhetsfråga. Stämmer det? Ska systemet också varna eller hänvisa till säkerhetsrutinen?
>
> Tack!

**Prioritering om tiden inte räcker:** 3, 2 och 4 först, eftersom de påverkar behörighet, arkitektur och datamodell mest. 1 och 5 kan bli antaganden.

### Svar på följdfrågorna
| # | Svar | Vad det ändrade |
|---|---|---|
| 1 | **Telefoner (fråga 2):** All personal har en egen jobbtelefon och sin egen inloggning. | Antagandet bekräftas: mobilanpassad webbapp och en inloggning per person. Varje ändring kan kopplas till en person. |
| 2 | **Uppkoppling (fråga 10):** Behövs inte i första versionen. Vi får utgå från att det finns uppkoppling. | Offline-stödet (IndexedDB) stryks ur första versionen och felflödena för "ingen uppkoppling" tas bort. Det blir **Won't** för nu. |
| 3 | **Passagerarmeddelanden (fråga 1 och 8):** Bara skiftledaren skickar dem. De visas på en publik sida för avgången utan inloggning, max 200 tecken, och inte i Mina Resor. | Antagandet bekräftas: bara skiftledaren skickar och passagerare loggar inte in. Maxlängden ändras från 160 till **200 tecken**. |
| 4 | **Terminalen (fråga 3):** Problem som inte hör till ett fartyg loggas på terminalen. Hamnpersonalen ser sin terminal och besättningen sitt fartyg. | Ett problem kopplas antingen till ett **fartyg** eller till en **terminal**. Ny behörighetsregel: man ser bara problemen för sin egen arbetsplats. Kräver en ny tabell TERMINAL. |
| 5 | **Säkerhet (fråga 9):** Den som är osäker frågar skiftledaren. Det finns ingen kategori "säkerhet", och appen visar en tydlig hänvisning till säkerhetsrapporteringen när man väljer kategori. | Ingen kategori för säkerhet. Hänvisningen till säkerhetsrapporteringen visas vid kategorivalet, inte som ett felflöde efter att man sparat. |
