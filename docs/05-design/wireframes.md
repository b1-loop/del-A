# Wireframes

Lo-fi wireframes för mobil. All personal har en egen jobbtelefon, och att logga ett problem måste fungera i mobilen (kundfråga 2). Vyerna bygger på kundens svar i [02 – Kundfrågor](../02-kundfragor.md). Fartyget M/S Nordvåg är påhittat.

Roller: **Personal** (Ida ombord, Omar i terminalen), **Skiftledare** (Anton), **Ruttansvarig** (Sara), **Passagerare** (läser bara).

---

## V1 – Inloggning (alla roller i personalen)
```
┌───────────────────────────┐
│        Serviceloggen      │
│                           │
│  Anställningsnummer       │
│  [_____________________]  │
│  Lösenord                 │
│  [_____________________]  │
│                           │
│      [   Logga in   ]     │
│                           │
│  Glömt lösenord?          │
└───────────────────────────┘
```
Varje person har en egen inloggning. Efter inloggningen visas startvyn för rollen och arbetsplatsen.

---

## V2 – Öppna problem på min arbetsplats (Personal, Skiftledare)
```
┌───────────────────────────┐
│ ☰  M/S Nordvåg            │
│ Gbg → Frederikshavn 18:45 │
├───────────────────────────┤
│ Öppna problem (3)         │
│ ┌───────────────────────┐ │
│ │▌Hytt 7312 – hytt      │ │
│ │ ▲ Hög                 │ │
│ │ Öppen · 19:10 · Ida   │ │
│ │ ↻ Återkommande        │ │
│ └───────────────────────┘ │
│ ┌───────────────────────┐ │
│ │▌Butik däck 7 – butik  │ │
│ │ Medel                 │ │
│ │ Öppen · 28 nov · Omar │ │
│ │ Följer med från 28 nov│ │
│ └───────────────────────┘ │
│ ┌───────────────────────┐ │
│ │▌Café däck 8 – wifi    │ │
│ │ Låg                   │ │
│ └───────────────────────┘ │
│                           │
│   [ + Logga problem ]     │
│   [ Arkiv ]               │
└───────────────────────────┘
```
Varje problem visar sin svårighetsgrad. Problem med Hög ligger överst (S8), sedan kommer återkommande problem och därefter de äldsta. Problemen hör till fartyget och följer med till nästa avgång tills de stängs. I terminalen visar rubriken "Terminal Göteborg" och terminalens problem i stället (kundfråga 3). Stängda problem visas inte här utan i arkivet.

---

## V3 – Logga problem (Personal)
```
┌───────────────────────────┐
│ ←  Logga problem          │
│    M/S Nordvåg · 18:45    │
├───────────────────────────┤
│ Kategori                  │
│ [ Hytt              ▾ ]   │
│ ┌───────────────────────┐ │
│ │ ⚠ Säkerhet loggas inte│ │
│ │ här. Använd säkerhets-│ │
│ │ rapporteringen.       │ │
│ └───────────────────────┘ │
│ Plats                     │
│ [ Hytt 7312            ]  │
│ Svårighetsgrad            │
│ [ Hög               ▾ ]   │
│ Beskrivning               │
│ [ Låset går inte att   ]  │
│ [ låsa                 ]  │
│                           │
│      [   Spara   ]        │
└───────────────────────────┘
```
Det finns ingen kategori för säkerhet, och hänvisningen syns vid kategorivalet (kundfråga 9). Svårighetsgraden är Låg, Medel eller Hög och måste väljas: inget är förvalt (S3). Om samma kategori och plats redan är öppen visas en dubblettvarning med knappen **[ Kommentera befintligt ]**.

---

## V4 – Problemdetalj (Personal, Skiftledare, Ruttansvarig)
```
┌───────────────────────────┐
│ ←  Hytt 7312              │
│    Hytt                   │
├───────────────────────────┤
│ (Öppen) (▲ Hög)           │
│ Låset går inte att låsa.  │
│ Loggad av Ida kl. 19:10   │
│ ↻ Återkommande: 3 gånger  │
│   på 30 dagar  [Arkiv ▸]  │
│ [ Rätta ]                 │
├───────────────────────────┤
│ Historik                  │
│ 19:10 Ida: loggade        │
│ 19:40 Ida: tekniker kallad│
├───────────────────────────┤
│ Vad gjordes? (krävs)      │
│ [_____________________]   │
│ [ Åtgärdad ]              │
│ [ Kan inte åtgärdas       │
│   ombord ]                │
└───────────────────────────┘
```
Bara skiftledaren ser knapparna för att stänga (kundfråga 1). Personalen ser i stället **[ Lägg till kommentar ]**, och ruttansvarig ser bara historiken. De tre statusarna kommer från kundfråga 5. **[ Rätta ]** visas för den som loggade problemet så länge samma skift pågår, och för skiftledaren på alla öppna problem (S6).

---

## V4b – Rätta problem (den som loggade, Skiftledare)
```
┌───────────────────────────┐
│ ←  Rätta problem          │
│    Hytt 7312              │
├───────────────────────────┤
│ Kategori                  │
│ [ Hytt              ▾ ]   │
│ Plats                     │
│ [ Hytt 7321            ]  │
│ Svårighetsgrad            │
│ [ Hög               ▾ ]   │
│ Beskrivning               │
│ [ Låset går inte att   ]  │
│ [ låsa                 ]  │
│                           │
│   [ Spara rättning ]      │
│ Det som stod förut sparas │
│ i historiken.             │
└───────────────────────────┘
```
Samma fält som i V3, ifyllda med det som står på problemet. Efter rättningen visar historiken i V4 vem som rättade, när, och vad som stod förut (S6). Inget raderas.

---

## V5 – Överlämning (Skiftledare)
```
┌───────────────────────────┐
│ ←  Överlämning skift 2→3  │
├───────────────────────────┤
│ Öppna problem som följer  │
│ med till nästa skift (3): │
│ • Hytt 7312 ↻ ▲ Hög       │
│ • Butik däck 7            │
│ • Café däck 8             │
├───────────────────────────┤
│ Kommentar till nästa skift│
│ [ Tekniker kommer 06:00 ] │
│                           │
│  [ Lämna över ]           │
├───────────────────────────┤
│ Nästa skiftledare:        │
│ ⏳ Ej kvitterad            │
└───────────────────────────┘
```
Alla öppna problem följer alltid med och kan inte väljas bort. Problem med svårighetsgrad Hög står överst och är utmärkta. Den mottagande skiftledaren ser samma vy med knappen **[ Kvittera ]**.

---

## V6 – Återkommande problem (Ruttansvarig)
```
┌───────────────────────────┐
│ ☰  Mönster                │
│    Göteborg–Frederikshavn │
│ Period: [ 30 dagar ▾ ]    │
│ Plats:  [ Alla      ▾ ]   │
├───────────────────────────┤
│ Per kategori              │
│ Hytt      ██████████ 14   │
│ Skyltning ██████      8   │
│ Butik     ████        5   │
│ Wifi      ██          3   │
├───────────────────────────┤
│ Återkommande, topp 5      │
│ M/S Nordvåg               │
│ 1. Hytt 7312         (3)  │
│ 2. Butik däck 7      (2)  │
│ Terminal Göteborg         │
│ 1. Gate B, skylt     (3)  │
│                     ▸     │
└───────────────────────────┘
```
Återkommande = samma kategori och plats inom 30 dagar (kundfråga 6). Varje fartyg har en egen lista med sina fem vanligaste återkommande problem de senaste 30 dagarna, det vanligaste först (S4), och terminalen har en egen lista. Filtret "Plats" väljer ett fartyg eller en terminal och visar då bara den listan.

---

## V7 – Skicka meddelande till passagerare (Skiftledare)
```
┌───────────────────────────┐
│ ←  Meddelande             │
│ Gbg → Frederikshavn 18:45 │
├───────────────────────────┤
│ Meddelande                │
│ ┌───────────────────────┐ │
│ │ Restaurangen stänger  │ │
│ │ 21:00 ikväll.         │ │
│ └───────────────────────┘ │
│ 34 / 200 tecken           │
│ Visas till: [ 21:00 ▾ ]   │
│                           │
│      [   Skicka   ]       │
│  [ Se som passagerare ]   │
└───────────────────────────┘
```
Bara skiftledaren skickar meddelanden, och de får vara högst 200 tecken (kundfråga 1 och 8).

---

## V8 – Meddelanden för min resa (Passagerare)
```
┌───────────────────────────┐
│  Din resa                 │
│ Gbg → Frederikshavn 18:45 │
├───────────────────────────┤
│ ℹ 20:15                   │
│ Restaurangen stänger      │
│ 21:00 ikväll.             │
├───────────────────────────┤
│ ℹ 19:30                   │
│ Butiken på däck 7 är      │
│ stängd.                   │
└───────────────────────────┘
```
En publik sida för avgången utan inloggning och utan koppling till Mina Resor (kundfråga 8).

---

## V9 – Arkiv (Personal, Skiftledare, Ruttansvarig)
```
┌───────────────────────────┐
│ ←  Arkiv                  │
│    M/S Nordvåg            │
├───────────────────────────┤
│ Sök                       │
│ [ hytt 7312            ]  │
│ Period: [ Senaste året ▾ ]│
├───────────────────────────┤
│ 3 träffar                 │
│ ┌───────────────────────┐ │
│ │▌Hytt 7312 – hytt      │ │
│ │ Åtgärdad 12 nov       │ │
│ │ "Bytte låscylinder"   │ │
│ └───────────────────────┘ │
│ ┌───────────────────────┐ │
│ │▌Hytt 7312 – hytt      │ │
│ │ Kan inte åtg. ombord  │ │
│ └───────────────────────┘ │
└───────────────────────────┘
```
Inget raderas. Stängda problem arkiveras och går att söka fram minst ett år bakåt (kundfråga 4).

---

## Huvudflöde per roll
| Roll | Flöde |
|---|---|
| Personal (Ida, fartyg) | V1 → V2 → V3 → V2 → V4 (kommentera) → V4b (rätta sitt eget problem samma skift) |
| Personal (Omar, terminal) | V1 → V2 (terminalen) → V3 → V2 |
| Skiftledare (Anton) | V1 → V2 → V4 (stäng) → V5 → V7 |
| Ruttansvarig (Sara) | V1 → V6 → V4 → V9 |
| Passagerare | V8 |
