title: Jag byggde en hel app från mobilen
date: 2026-12-12
description: Ingen dator, ingen Android Studio, ingen emulator. Så byggdes Novila, från första rad kod till Google Play, med bara en telefon.
---
Novila finns på Google Play. Varje rad kod, varje test och varje release är startad från min telefon. Jag har inte
öppnat Android Studio en enda gång för Novila, och appen har aldrig körts i en emulator. Det här är berättelsen om hur
det gick till, och varför det fungerade bättre än jag trodde.

## Varför från mobilen?

Tre skäl, och alla tre är sanna.

- **Appen fanns inte.** Jag ville ha något som kopplar ihop sömn, träning och mat, och som är snällt: inga streaks som
  bryts, inga röda nollor, inga poäng som sjunker. Jag hittade den inte, så jag byggde den.
- **Jag var nyfiken.** Jag har jobbat som utvecklare länge, och ville veta hur långt man faktiskt kommer med AI-kodning
  när telefonen är det enda verktyget.
- **Det var det jag hade.** Ingen dator att sitta vid, men en telefon som alltid är med.

En sak för att undvika missförstånd: AI:n är verktyget jag bygger *med*. Appen själv har ingen AI. Varje råd i Novila
kommer från fasta, testade regler på telefonen, och appen säger alltid varför.

## Hur en dag ser ut

Jag skriver till Claude Code på svenska vad jag vill: "Idag-fliken ska inte visa en nolla innan man loggat något", eller
"lägg till en övning för bålen". En session i molnet hämtar koden, läser reglerna för just den delen av appen, gör
ändringen, kör testerna och öppnar en pull request. Jag läser, frågar, ber om ändringar och bestämmer.

Som erfaren utvecklare var det den stora omställningen. Mitt jobb flyttade från att skriva kod till att bestämma vad som
ska byggas, hur det ska kännas och när det är klart. Tangentbordet var aldrig flaskhalsen. Det var tydligheten.

## Det svåraste: allt måste hända i molnet

Utan dator finns ingen emulator, ingen `adb` och ingen knapp som säger "kör". Allt bevis på att något fungerar måste
skapas någon annanstans och komma tillbaka till telefonen.

- **Ett kvitto, inte ett löfte.** Ett skript bygger appen och kör testerna i en molnsession och skriver ett kvitto som
  hör till exakt den versionen av koden. Inget räknas som klart utan ett kvitto som håller.
- **Skärmar som bilder.** Varje skärm i appen har en förhandsvisning som renderas till en skärmdump i testerna. Ändras
  något i utseendet syns skillnaden som bild, och den bilden tittar jag på i telefonen.
- **En egen byggpool.** När GitHubs vanliga byggen inte räckte byggde vi en pool av molnsessioner som verifierar
  varandras ändringar, kör dem i ordning och mergar det som är grönt. Behövs mer kraft finns en egen byggmaskin i en
  virtuell maskin.
- **Även iPhone.** Det mesta av Novila är delad kod med iOS. iPhone-appen byggs på Mac-datorer i molnet och körs i en
  simulator där, och jag ser resultatet i telefonen.

Det tog tid att få på plats. Men när det väl satt blev det tryggare än att bygga lokalt, eftersom ingenting byggde på
"det fungerar på min dator".

## Ordning är allt

En AI som skriver kod gör det du ber om, inte det du menar. Därför har Novila mycket skrivet om sig självt: vad appen tror
på, en regelfil för varje del av appen, en beskrivning av varje funktion och en enda lista över vad som byggs härnäst.

Den viktigaste regeln heter stegen: när ett nytt slags misstag dyker upp rättas det *och görs omöjligt* i samma ändring.
Först med typer i koden, sedan med lint-regler, sedan med arkitekturtester. En regel i text är sista utvägen. Så blir
samma misstag aldrig gjort två gånger, oavsett vilken session som skriver koden.

## Det som gick fortast

Den första pull requesten öppnades den 14 oktober 2026. Ett slutet test på Google Play startade den 17 november, och i
december blev Novila publik.

- Runt 690 pull requests, nästan alla mergade.
- Omkring 160 000 rader Kotlin, i 8 funktionsdelar och 25 kärnmoduler.
- Hundratals testfiler och en skärmdump för varje förhandsvisning.

Kalendern säger två månader, men det är inte två månader av arbete. Den tid jag faktiskt har lagt är otroligt kort.
Mycket hände medan jag gjorde annat, och jag kom tillbaka till en färdig pull request att läsa.

![Idag-fliken i Novila](screens/today.webp)

## Vad jag tar med mig

Telefonen var aldrig begränsningen. Det som avgör är hur tydligt man kan säga vad man vill, och hur väl man bygger
skydd mot sina egna misstag. Det gäller för övrigt hälsa också: små steg, tydliga regler och snällhet mot sig själv
räcker långt.

Novila är gratis på [Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=sv). Din data stannar på
din telefon.
