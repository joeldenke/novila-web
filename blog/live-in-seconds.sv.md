title: Från idé till telefonen på sekunder
date: 2026-12-17
description: För första gången syntes en ändring från molnet direkt i appen i min telefon, utan ominstallation och utan omstart. Om Niodyne, och om att man inte behöver ett skrivbord för att bygga något på riktigt.
---
Idag hände något jag har väntat på länge. Jag bad om en ändring i Novila, och några sekunder senare stod den där, i
appen som redan var öppen i min telefon. Ingen ny installation, ingen omstart. Skärmen var kvar där jag var.

## Vad som hände

Jag bygger Novila bara från telefonen. Ingen dator, ingen Android Studio. Koden skriver jag tillsammans med
[Claude Code](https://claude.com/product/claude-code) i en session i molnet, och jag testar i samma telefon som jag
skriver från.

Hittills har varje ändring betytt samma sak: vänta på ett nytt testbygge, installera det, öppna appen igen och leta
sig tillbaka till rätt skärm. Det fungerar, men det är långt mellan tanke och känsla.

Idag ändrade vi rubriken på välkomstskärmen. Bygget av ändringen tog ungefär sex sekunder. Att skicka den till
telefonen och lägga in den i den körande appen tog ungefär arton. Sedan stod den nya rubriken där, i min Pixel, mitt
i appen som redan var igång.

Det är en liten ändring. Men känslan var stor.

## Hur det fungerar

Verktyget heter Niodyne, och det är vårt eget, litet och byggt för just det här.

- **Bara det som ändrats.** I stället för en hel app byggs bara de delar av koden som faktiskt ändrades.
- **Rakt in i appen som kör.** Delarna skickas till telefonen och byts in i den körande appen, via Androids egen
  felsökningskoppling, trådlös felsökning.
- **Ett privat nät.** Molnet når telefonen genom mitt eget privata nätverk i Tailscale, inte via något öppet på
  internet.
- **En liten hjälpapp för parkopplingen.** Android tillåter bara att man parkopplar medan parkopplingsrutan syns på
  skärmen. En liten hjälpapp i telefonen sköter därför den första parkopplingen direkt från notisfältet. Den görs en
  gång.

## Vad det inte rör

Det här finns bara i testbyggen. Versionen man laddar ner från Google Play har det aldrig. Och det har inget med din
hälsodata att göra: Novila håller den på telefonen, och appen gör inga nätverksanrop.

## Ärligt om gränserna

Det här är nytt, och det finns saker det inte klarar än.

- Ändrar jag texter eller andra resurser, eller lägger till nya metoder i koden, behövs fortfarande en snabb
  ominstallation.
- Vi finslipar det fortfarande. Just nu jobbar vi med skärmar som inte har öppnats än, så att en ändring syns även där.

Det är okej. Det mesta jag ändrar under en kväll är små justeringar, och de syns nu på sekunder.

## Varför det spelar roll

När avståndet mellan en idé och att hålla den i handen krymper till sekunder, ändras hur man bygger. Man vågar prova
mer. Man ser direkt om något känns rätt, i stället för att gissa och vänta. Det är samma sak som gäller hälsa: korta,
snälla återkopplingar gör det lättare att fortsätta.

Och allt det här händer fast den enda dator jag har är telefonen i fickan. Man behöver inget skrivbord för att bygga
något på riktigt. Man behöver en idé, lite tålamod och verktyg som möter en där man är.

![Idag-fliken i Novila](screens/today.webp)

Novila är gratis på [Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=sv). Din data stannar på
din telefon.
