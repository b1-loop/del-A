# 05 – Design

## Skisser
Lo-fi skiss av huvudflödet innan wireframes och prototyp: personalen loggar, skiftledaren stänger och lämnar över. Skissen är digital och gjord med AI (se [AI-loggen](../ai-logg.md)), inte på papper.

<img src="skiss-1-huvudflode.png" width="900" alt="Skiss av huvudflödet: öppna problem, logga problem, stänga problem och överlämning">

### Skärmdumpar från prototypen
Tagna från den klickbara prototypen med påhittad data, efter kundens svar.

| | |
|---|---|
| **V1 – Inloggning** | **V2 – Öppna problem på fartyget** |
| <img src="bilder/v1-inloggning.png" width="260" alt="V1 – Inloggning"> | <img src="bilder/v2-min-avgang.png" width="260" alt="V2 – Öppna problem på fartyget"> |
| **V2 – Öppna problem i terminalen** | **V3 – Logga problem** |
| <img src="bilder/v2b-terminal.png" width="260" alt="V2 – Öppna problem i terminalen"> | <img src="bilder/v3-logga-problem.png" width="260" alt="V3 – Logga problem"> |
| **V4 – Problemdetalj (skiftledare)** | **V5 – Överlämning** |
| <img src="bilder/v4-problemdetalj.png" width="260" alt="V4 – Problemdetalj (skiftledare)"> | <img src="bilder/v5-overlamning.png" width="260" alt="V5 – Överlämning"> |
| **V6 – Återkommande problem** | **V7 – Meddelande till passagerare** |
| <img src="bilder/v6-aterkommande.png" width="260" alt="V6 – Återkommande problem"> | <img src="bilder/v7-meddelande.png" width="260" alt="V7 – Meddelande till passagerare"> |
| **V8 – Meddelanden för min resa** | **V9 – Arkiv** |
| <img src="bilder/v8-passagerare.png" width="260" alt="V8 – Meddelanden för min resa"> | <img src="bilder/v9-arkiv.png" width="260" alt="V9 – Arkiv"> |
| **V4b – Rätta problem** | |
| <img src="bilder/v4b-ratta.png" width="260" alt="V4b – Rätta problem"> | |

## Wireframes
Nio vyer och en undervy: se [wireframes.md](wireframes.md).

1. V1 – Inloggning
2. V2 – Öppna problem på min arbetsplats (fartyg eller terminal)
3. V3 – Logga problem, med hänvisning till säkerhetsrapporteringen
4. V4 – Problemdetalj, där bara skiftledaren kan stänga, och V4b – Rätta problem
5. V5 – Överlämning
6. V6 – Återkommande problem
7. V7 – Skicka meddelande till passagerare
8. V8 – Meddelanden för min resa
9. V9 – Arkiv

## Vad kundens svar ändrade i designen
| Kundfråga | Ändring |
|---|---|
| 1 | Personalen ser "Lägg till kommentar". Bara skiftledaren ser knapparna för att stänga. |
| 3 | Ny roll i prototypen: personal i terminalen, som bara ser terminalens problem. |
| 4 | Ny vy V9 – Arkiv. Stängda problem försvinner från V2 men går att söka fram. |
| 5 | Statusarna Öppen, Åtgärdad och Kan inte åtgärdas ombord. Kommentar krävs för att stänga. |
| 6 | "Återkommande" visas när samma kategori och plats har loggats flera gånger på 30 dagar. |
| 8 | Meddelanden får vara högst 200 tecken. |
| S3, S8 (svar till andra i klassen) | Fältet svårighetsgrad (Låg, Medel, Hög) i V3, utan förval. Svårighetsgraden visas i V2, V4 och V5, och problem med Hög ligger överst. Infört efter lärarens återkoppling. |
| 9 | Ingen kategori för säkerhet. Hänvisningen visas direkt under kategorivalet. |
| S4 (svar till andra i klassen) | V6 visar de fem vanligaste återkommande problemen per fartyg de senaste 30 dagarna, i stället för en gemensam lista för rutten. Terminalen har en egen lista. Infört efter lärarens återkoppling. |
| S6 (svar till andra i klassen) | Ny undervy V4b – Rätta problem. Den som loggade ett problem kan rätta det samma skift, och skiftledaren kan rätta alla öppna. Det som stod förut visas i historiken. Infört efter lärarens återkoppling. |

## Klickbar prototyp
Länk: https://b1-loop.github.io/del-A/docs/05-design/

Källkod: [prototyp.html](prototyp.html). [index.html](index.html) är samma prototyp som en fristående sida för GitHub Pages.

Huvudflöde per roll: se tabellen längst ner i [wireframes.md](wireframes.md).
