title: Jag byggde en hel app från mobilen
date: 2026-12-12
description: Utvecklad och testad i samma telefon. Så byggdes Novila med Claude, många sessioner samtidigt, Hive, Revyl och en egen verifieringskedja.
---
Novila finns på Google Play. Varje rad kod, varje test och varje release är startad från min telefon, och det är samma
telefon som jag testar appen i. Det här är berättelsen om hur det gick till, och varför det fungerade bättre än jag
trodde.

## Varför från mobilen?

Tre skäl, och alla tre är sanna.

- **Appen fanns inte.** Jag ville ha något som kopplar ihop sömn, träning och mat, och som är snällt: inga streaks som
  bryts, inga röda nollor, inga poäng som sjunker. Jag hittade den inte, så jag byggde den.
- **Jag var nyfiken.** Jag har jobbat som utvecklare länge, och ville veta hur långt man faktiskt kommer med AI-kodning
  när telefonen är det enda verktyget.
- **Det var det jag hade.** Ingen dator att sitta vid, men en telefon som alltid är med.

En sak för att undvika missförstånd: AI:n är verktyget jag bygger *med*. Appen själv har ingen AI. Varje råd i Novila
kommer från fasta, testade regler på telefonen, och appen säger alltid varför.

## Hur en kväll ser ut

Jag skriver till [Claude Code](https://claude.com/product/claude-code) på svenska vad jag vill: "Idag-fliken ska inte visa en nolla innan man loggat något", eller
"lägg till en övning för bålen". En session i molnet hämtar koden, läser reglerna för just den delen av appen, gör
ändringen, kör testerna och öppnar en pull request. Jag läser, frågar, ber om ändringar och bestämmer.

Som erfaren utvecklare var det den stora omställningen. Mitt jobb flyttade från att skriva kod till att bestämma vad som
ska byggas, hur det ska kännas och när det är klart. Tangentbordet var aldrig flaskhalsen. Det var tydligheten.

## Samma telefon bygger och testar

Telefonen är både min arbetsplats och min testenhet. Jag ber om en ändring, läser pull requesten, tittar på skärmarna och
installerar sedan testbygget i samma telefon för att känna hur det faktiskt är att använda. Utvecklingen och testandet
sker på samma ställe, några sekunder ifrån varandra.

Det som gör det möjligt är att allt tungt händer någon annanstans, i ett par verktyg som jobbar ihop:

- **[Claude Code](https://claude.com/product/claude-code), i många sessioner samtidigt.** Varje session i molnet har en enda uppgift: en funktion, en rättning, en text.
  Flera sessioner arbetar parallellt på var sin gren, och jag hoppar mellan dem i telefonen.
- **En egen verifieringskedja.** Ett skript bygger appen och kör testerna, och skriver ett kvitto som hör till exakt den
  versionen av koden. Inget räknas som klart utan ett kvitto som håller. Varje skärm renderas också till en skärmdump,
  så en ändring i utseendet syns som bild.
- **En pool som verifierar.** En övervakande session tar emot grenar från de andra, låter varma verifieringssessioner
  bygga och testa dem i ordning, låter en session granska utseendet och mergar det som är grönt.
- **[Hive](https://hive.codes).** Ett ställe där agenter delar upp ett större jobb i parallella delar, var och en på sin egen maskin och sin
  egen gren. Hives maskiner bygger också Novila när GitHubs vanliga byggen inte räcker till.
- **[Revyl](https://revyl.com).** Det mesta av Novila är delad kod med iOS. iPhone-appen byggs på Revyls Mac-datorer i molnet och körs där, och
  jag styr och ser den från telefonen.

Det tog tid att få kedjan på plats. Men när den väl satt blev det tryggare än att bygga lokalt, eftersom ingenting
byggde på "det fungerar på min dator".

## Ordning är allt

En AI som skriver kod gör det du ber om, inte det du menar. Därför har Novila mycket skrivet om sig självt: vad appen tror
på, en regelfil för varje del av appen, en beskrivning av varje funktion och en enda lista över vad som byggs härnäst.

Den viktigaste regeln heter stegen: när ett nytt slags misstag dyker upp rättas det *och görs omöjligt* i samma ändring.
Först med typer i koden, sedan med lint-regler, sedan med arkitekturtester. En regel i text är sista utvägen. Så blir
samma misstag aldrig gjort två gånger, oavsett vilken session som skriver koden.

## Det som gick fortast

Från den första pull requesten till en app på Google Play gick det fort, och mycket hände parallellt.

- Runt 690 pull requests, nästan alla mergade.
- Omkring 160 000 rader Kotlin, i 8 funktionsdelar och 25 kärnmoduler.
- Hundratals testfiler och en skärmdump för varje förhandsvisning.

Novila är inget heltidsjobb. Allt är byggt sporadiskt, på kvällar och helger, en stund här och en stund där. Kalendern
säger två månader, men den tid jag faktiskt har lagt är otroligt kort. Mycket hände medan jag gjorde annat: flera
sessioner arbetade samtidigt, och jag kom tillbaka till färdiga pull requests att läsa.

![Idag-fliken i Novila](screens/today.webp)

## Vad jag tar med mig

Telefonen var aldrig begränsningen. Det som avgör är hur tydligt man kan säga vad man vill, och hur väl man bygger
skydd mot sina egna misstag. Det gäller för övrigt hälsa också: små steg, tydliga regler och snällhet mot sig själv
räcker långt.

Novila är gratis på [Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=sv). Din data stannar på
din telefon.
