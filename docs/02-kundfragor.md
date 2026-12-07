# 02 – Kundfrågor

Frågor ställda till kunden på Learnpoint den 30 nov. Kunden (Robin, driftchef ombordservice) svarade i ett eget inlägg i samma ordning som mina frågor.

> **Rättelse:** Först kopplade jag fel svar till mina frågor. Svaren S1–S10 längre ner skrev kunden till andra i klassen (Klas och Pauline). Kunden påpekade det, och tabellen nedan bygger nu på svaret till mig. S1–S10 står kvar som bakgrund, eftersom de gäller samma case.

## Mina frågor
| # | Fråga | Kundens svar | Vad det ändrade i lösningen |
|---|---|---|---|
| 1 | Vem får markera ett problem som åtgärdat, och vem får skicka meddelanden till passagerarna? | Skiftledaren markerar ett problem som åtgärdat. Bara skiftledaren får skriva meddelanden till passagerarna. | Behörighetsmatrisen: personalen loggar och kommenterar, men bara **skiftledaren stänger** problem och skickar meddelanden. Ger en missbruksberättelse: personal som försöker stänga ett problem nekas. |
| 2 | Har all personal en egen telefon som de får använda i jobbet, eller delar de enheter? | All personal har en egen jobbtelefon. Det viktigaste flödet, att logga ett problem, måste fungera i mobilen. | Antagandet bekräftas: mobilanpassad webbapp och en inloggning per person. Flödet "logga problem" designas först för mobil. |
| 3 | Hur ska problem loggas som inte hör till en avgång, t.ex. en skylt i terminalen, och vem ska se dem? | Problem i terminalen loggas på terminalen, inte på en avgång. Hamnpersonalen ser sin terminal, besättningen sitt fartyg. | Ett problem kopplas till antingen ett **fartyg** eller en **terminal**. Ny tabell TERMINAL. Användare kopplas till sin arbetsplats och ser bara dess problem. |
| 4 | Hur länge ska ett loggat problem sparas, och ska gamla problem gå att söka fram? | Inget raderas. Lösta problem arkiveras och ska gå att söka fram, minst ett år bakåt. | Ingen kan radera. Lösta problem arkiveras och syns i en sökfunktion. Krav: minst ett års historik. |
| 5 | Vilka lägen kan ett problem ha, t.ex. åtgärdat, ej åtgärdat eller oklart, och måste man skriva vad som gjordes när det åtgärdas? | Tre lägen räcker: Öppen, Åtgärdad och Kan inte åtgärdas ombord. När man stänger ett problem skriver man kort vad som gjordes. | Statusarna blir **Öppen**, **Åtgärdad** och **Kan inte åtgärdas ombord**. "Oklart" och "Pågår" stryks. En kommentar krävs vid båda stängningslägena. |
| 6 | När räknas två problem som samma problem, och vad vill ni kunna göra när ett problem kommer tillbaka? | Samma kategori och samma plats (t.ex. hytt 7312) inom 30 dagar. Då ska det markeras "återkommande" och synas för ruttansvarig. | `recurrenceKey` = kategori + plats, med ett fönster på **30 dagar**. Problemet markeras automatiskt som återkommande och visas i ruttansvarigs mönstervy. |
| 7 | Vad är viktigast att systemet kan från start: logga problem, överlämning, se mönster eller meddelanden till passagerarna? | Logga och lämna över problem mellan skift. Mönster kommer i andra hand och passagerarmeddelanden sist. | MoSCoW: **Must** = logga problem och överlämning. **Should** = återkommande problem och mönstervy. **Could** = passagerarmeddelanden. |
| 8 | Var ska passagerarna se meddelandena, t.ex. i Mina Resor, på en skärm ombord eller som en notis i telefonen? | På en publik sida för avgången, utan inloggning. Kort text, max 200 tecken. Ingen koppling till Mina Resor i första versionen. | Antagandet bekräftas: publik sida per avgång. Maxlängden ändras från 160 till **200 tecken**. |
| 9 | Vad ska hända om någon loggar något som egentligen är en säkerhetsfråga? Ska systemet varna, stoppa eller hänvisa till säkerhetsrapporteringen? | Säkerhet ska inte loggas här. Appen visar en tydlig hänvisning till säkerhetsrapporteringen när man väljer kategori, och kategorin "säkerhet" ska inte finnas. | Ingen säkerhetskategori. Hänvisningen visas vid kategorivalet, inte som ett felflöde efter att man sparat. |
| 10 | Måste systemet fungera när det inte finns internet ombord, t.ex. ute till sjöss, och vad händer med det som loggats under tiden? | Det är inte viktigt i första versionen. Vi utgår från att det finns uppkoppling. | Offline-stödet (IndexedDB) stryks. Felflödena om "ingen uppkoppling" tas bort. **Won't** i första versionen. |

## Svar till andra i tråden (bakgrund)
De här svaren skrev kunden till andra i klassen. De är inte svar på mina frågor, men de gäller samma case och ger mer detaljer.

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
Jag skickade den här kommentaren när jag trodde att S1–S10 var svaren till mig och att flera frågor var obesvarade. Kunden svarade med en hänvisning till rätt inlägg och en kort sammanfattning. Svaren på följdfrågorna stämmer med svaret på mina frågor, med ett tillägg: varje person har en egen inloggning.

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
