# Wireframes

Lo-fi wireframes för mobil, eftersom personalen antas använda sin egen telefon (se kundfråga 2). Vyerna justeras när kunden har svarat.

Roller: **Personal** (Ida), **Skiftledare** (Anton), **Ruttansvarig**, **Passagerare** (läser bara).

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
Efter inloggning skickas man till startvyn för sin roll.

---

## V2 – Min avgång (Personal, Skiftledare)
```
┌───────────────────────────┐
│ ☰  Göteborg → Kiel   ⟳    │
│    30 nov 18:45 · Skift 2 │
├───────────────────────────┤
│ Öppna problem (3)         │
│ ┌───────────────────────┐ │
│ │ 🔴 Hytt 7214 går ej   │ │
│ │    att låsa · 19:10   │ │
│ │    ↻ Återkommande     │ │
│ └───────────────────────┘ │
│ ┌───────────────────────┐ │
│ │ 🟡 Butik däck 7: skylt│ │
│ │    säger öppet · 20:02│ │
│ └───────────────────────┘ │
│ ┌───────────────────────┐ │
│ │ ⚪ Oklart: wifi café  │ │
│ └───────────────────────┘ │
│ Åtgärdade (5)        ▸    │
│                           │
│   [ + Logga problem ]     │
└───────────────────────────┘
```
Ida ser direkt om problemet redan är loggat, innan hon loggar ett nytt.

---

## V3 – Logga problem (Personal)
```
┌───────────────────────────┐
│ ←  Logga problem          │
├───────────────────────────┤
│ Kategori                  │
│ [ Hytt              ▾ ]   │
│ Plats                     │
│ [ Hytt 7214            ]  │
│ Beskrivning               │
│ ┌───────────────────────┐ │
│ │ Låset fungerar inte,  │ │
│ │ passageraren flyttad  │ │
│ └───────────────────────┘ │
│ [ 📷 Lägg till bild ]     │
│                           │
│ ⚠ Är det en säkerhetsfråga│
│   → följ säkerhetsrutinen │
│                           │
│      [   Spara   ]        │
└───────────────────────────┘
```
Avgången fylls i automatiskt. Varningen om säkerhet hör ihop med kundfråga 9.

---

## V4 – Problemdetalj (Personal, Skiftledare)
```
┌───────────────────────────┐
│ ←  Hytt 7214 går ej att   │
│    låsa                   │
├───────────────────────────┤
│ Status:  🔴 Ej åtgärdat   │
│ Loggad: Ida · 19:10       │
│ ↻ Samma problem 3 ggr     │
│   senaste 30 dagarna  ▸   │
├───────────────────────────┤
│ Historik                  │
│ 19:10 Ida: loggade        │
│ 19:40 Ida: tekniker kallad│
├───────────────────────────┤
│ [ Åtgärdat ] [ Oklart ]   │
│ Vad gjordes? (krävs)      │
│ [_____________________]   │
└───────────────────────────┘
```
Statusarna kommer från kundfråga 5 och kan ändras efter svaret.

---

## V5 – Överlämning (Skiftledare)
```
┌───────────────────────────┐
│ ←  Överlämning skift 2→3  │
├───────────────────────────┤
│ Öppna problem som följer  │
│ med till nästa skift:     │
│ ☑ Hytt 7214 – ej låsbar   │
│ ☑ Butik däck 7 – skylt    │
│ ☑ Wifi café – oklart      │
├───────────────────────────┤
│ Kommentar till nästa skift│
│ ┌───────────────────────┐ │
│ │ Tekniker kommer 06:00 │ │
│ └───────────────────────┘ │
│                           │
│  [ Lämna över ]           │
├───────────────────────────┤
│ Nästa skiftledare:        │
│ ⏳ Ej kvitterad            │
└───────────────────────────┘
```
Den mottagande skiftledaren ser samma vy med knappen **[ Kvittera ]**.

---

## V6 – Återkommande problem (Ruttansvarig)
```
┌───────────────────────────┐
│ ☰  Mönster: Göteborg–Kiel │
│ Period: [ 30 dagar ▾ ]    │
├───────────────────────────┤
│ Per kategori              │
│ Hytt      ██████████ 14   │
│ Skyltning ██████      8   │
│ Butik     ████        5   │
│ Wifi      ██          3   │
├───────────────────────────┤
│ Mest återkommande         │
│ 1. Hytt 7214 lås    (6)   │
│ 2. Skylt terminal B (4)   │
│ 3. Butik däck 7     (3)   │
│                     ▸     │
└───────────────────────────┘
```

---

## V7 – Skicka meddelande till passagerare (Skiftledare)
```
┌───────────────────────────┐
│ ←  Meddelande             │
├───────────────────────────┤
│ Avgång: Göteborg → Kiel   │
│         30 nov 18:45      │
│ Meddelande (max 160 tkn)  │
│ ┌───────────────────────┐ │
│ │ Restaurangen stänger  │ │
│ │ 21:00 ikväll.         │ │
│ └───────────────────────┘ │
│ Visas till: [ 21:00 ▾ ]   │
│                           │
│ Förhandsvisning ▸         │
│      [   Skicka   ]       │
└───────────────────────────┘
```
Vem som får skicka och var meddelandet visas avgörs av kundfråga 1 och 8.

---

## V8 – Meddelanden för min resa (Passagerare)
```
┌───────────────────────────┐
│  Din resa                 │
│  Göteborg → Kiel 18:45    │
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
Passagerarna läser bara och loggar inte in, så länge kundfråga 8 inte säger något annat.

---

## Huvudflöde per roll
| Roll | Flöde |
|---|---|
| Personal (Ida) | V1 → V2 → V3 → V2 → V4 |
| Skiftledare (Anton) | V1 → V2 → V4 → V5 → V7 |
| Ruttansvarig | V1 → V6 → V4 |
| Passagerare | V8 |
