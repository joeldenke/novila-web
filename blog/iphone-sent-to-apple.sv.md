title: Novila för iPhone är inskickad till Apple
date: 2026-12-25
description: Tjugo dagar efter den första skärmen på en iPhone är Novila inskickad till App Store. Om vad som ligger hos Apple nu, och ett tack till Revyl, Hive och de andra som gjorde det möjligt.
---
"iPhone-vänner, jag har inte glömt er." Så skrev jag när Novila visades upp på Product Hunt i början av december.

Den 5 december syntes en enda skärm från Novila på en iPhone för första gången. På juldagen, tjugo dagar senare, skickade
jag in hela appen till App Store. Jag äger fortfarande ingen Mac.

Den går inte att ladda ner än. Först ska Apple granska den. Men den är inskickad, och det är värt att stanna upp vid. Dels
för att det är en stor dag för en liten app, dels för att jag inte hade kommit hit själv.

## Vad som ligger hos Apple nu

Att skicka in en app är mer än att skicka en fil. Det här är vad de som granskar Novila har framför sig:

- **Appen.** Version 1.0, provad på riktiga iPhones först.
- **Sidan i App Store.** Texterna på svenska och engelska, och åtta skärmbilder på varje språk. Alla visar iPhone-appens
  egna skärmar, med påhittad data.
- **Svaret om din data.** Alla appar måste berätta vad de samlar in om dig. Novilas svar är det kortaste som finns:
  ingenting.
- **Ett brev till granskaren.** Hur man kommer igång, varför appen vill läsa från Apple Hälsa och att allt fungerar även
  om man säger nej. Och att Novila ger allmänna råd och inte är vård.

Det svåra var inte att fylla i det. Det svåra var att allt som står där skulle vara sant. Varje mening på butikssidan är
jämförd med hur appen faktiskt fungerar, och det som inte stämde fick skrivas om.

## Tack vare Revyl och kompisarna

En iPhone-app kan bara byggas på en Mac. Jag bygger Novila från en Android-telefon. Egentligen borde berättelsen ha tagit
slut där.

**[Revyl](https://revyl.com)** är skälet till att den inte gjorde det. De har Mac-datorer i molnet, och en iPhone som jag
kan se och styra i telefonens webbläsare. Där provade vi den allra första skärmen. Jag såg inspelningen på min telefon och
bestämde att det här håller. Två dagar senare startade hela appen där för första gången. Den första versionen i TestFlight
byggdes också hos dem, och skärmbilderna i App Store är tagna på deras iPhone. Utan Revyl hade iPhone-appen fortfarande
varit en rad på en lista.

**[Hive](https://hive.codes)** är skälet till att jag hittade Revyl. Det var där jag fick tipset. Hive låter flera agenter
dela på ett större jobb, var och en på sin egen maskin, och det har burit mycket av arbetet.

**[Claude Code](https://claude.com/product/claude-code)** är den jag bygger med varje dag. Jag säger på svenska vad jag
vill, och den skriver koden, kör testerna och visar mig resultatet. Appen själv har ingen AI, men den är byggd med en.

**[Kotlin och Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/)** från JetBrains gjorde att
Android-appen kunde bli en iPhone-app i stället för att skrivas en gång till.

**[fastlane](https://fastlane.tools), [GitHub](https://github.com) och [1Password](https://1password.com)** tog den sista
biten. GitHubs Mac-datorer bygger versionen som går till Apple, fastlane skickar in den, och 1Password vaktar nycklarna.

Det är lätt att säga att man har byggt något själv. Jag har bestämt vad Novila ska vara och hur den ska kännas. Men vägen
till iPhone är byggd av många, och de flesta av dem har jag aldrig träffat. Tack.

Vill du veta hur det gick till i detalj, med alla vägval och allt som bråkade, finns det i
[En iPhone-app utan Mac](https://novila.app/sv/blogg/iphone-without-a-mac/).

## En app för den som undrar

Många appar kan mäta hur du sov. Färre hjälper dig med nästa fråga: vad gör jag med det?

Novila är för dig som är nyfiken på vad som fungerar för just dig. Inte för den som vill jaga siffror, utan för den som
vill förstå hur sömn, träning och mat hänger ihop i det egna livet. Du loggar lite, eller låter Apple Hälsa göra det,
och Novila berättar med vanliga ord vad som verkar höra ihop.

![Idag-fliken i Novila på iPhone](iphone-today.webp)

Och den gör det snällt. Inget betyg på din natt, inga röda siffror och inga dagar i rad att förlora. En dag utan logg
är bara okänd, inte misslyckad. Vilodagar räknas också.

## Testa på dig själv

Säg att du undrar om skärmen i sängen påverkar hur du sover. Du kan läsa vad som gäller för folk i allmänhet, men det
svarar inte på hur det är för dig. I Novila kan du ta reda på det:

- **Du väljer en fråga.** Till exempel sent kaffe, skärm i sängen eller en promenad på morgonen.
- **Novila lottar dagarna.** Fjorton dagar, några med och några utan. Lottningen gör att det inte bara blir de lugna
  kvällarna som får vara utan skärm.
- **Du lever som vanligt.** Passar en dag inte kan du byta den mot en annan samma vecka. Blev det inte som planerat
  räknas den dagen helt enkelt inte.
- **Dina egna nätter svarar.** Novila jämför hur länge du sov och hur utvilad du kände dig, och säger hur säkert svaret
  är.

Ibland är svaret att det inte gör någon skillnad som är värd att bry sig om. Ibland räcker nätterna inte, och då säger
Novila det i stället för att gissa. Båda är bra svar. Du slipper kämpa med något som inte spelar roll för dig.

Och om något fungerar kan du behålla det som en vana.

![Skärmen med upptäckter i Novila på iPhone, med påhittad exempeldata](store-discoveries-sv.webp)

Allt det här görs med fasta regler, inte AI. Därför kan Novila alltid förklara varför den säger som den gör.

## Resten av dagen

Runt experimenten finns det du behöver till vardags:

- **Träning.** Ett veckoprogram som följer dina dagar, din tid och de redskap du har. En ritad figur visar varje övning
  och vilka muskler som arbetar. Har du lite ork blir passet lättare.
- **Sömn.** Logga natten själv eller läs den från Apple Hälsa, och se hur regelbundet du sover.
- **Mat.** En matdagbok i vanliga ord, utan kalorier, och fler än 40 recept efter hur du äter och vad du inte tål.
- **Andning.** Korta, lugna övningar för kvällen.

![Ett styrkepass i Novila på iPhone](store-workout-sv.webp)

## Hemma på iPhone

En app som kommer från Android ska inte kännas som en gäst på iPhone. Därför är ramen byggd med Apples egna verktyg,
och det som är särskilt med iPhone får vara det:

- **Apple Hälsa.** Novila kan läsa steg, aktiva kalorier, träningspass och sömn, bara det du säger ja till. Den skriver
  inget tillbaka. Har du en Apple Watch kan nätterna och passen komma in den vägen.
- **Låsskärmen och Dynamic Island.** Ett styrkepass, en andningsövning eller stegen i ett recept syns där medan du
  håller på, så att du slipper leta upp appen med degiga händer.
- **Widgeten.** Nästa steg i din dag på hemskärmen, och ett glas vatten med ett tryck.
- **Siri, Genvägar och Kontrollcenter.** Logga ett glas vatten eller en vana utan att öppna appen.

### Det som inte följde med

En app på iPhone kan inte läsa klockans alarm eller slå på ett fokusläge. De delarna finns bara på Android, och appen
låtsas inte något annat. Någon egen app för Apple Watch finns inte heller än.

## Din data stannar hos dig

Löftet är detsamma som på Android. Inget konto, ingen reklam och inga analysverktyg. Det du loggar ligger krypterat i
din iPhone, och Novila har ingen kod som ansluter till internet. Det Novila läser från Apple Hälsa hamnar aldrig i
iCloud.

Du kan spara en egen kopia när du vill, och radera allt när du vill. Kopian fungerar dessutom mellan Android och iPhone,
så byter du telefon kan du ta med dig dina dagar.

## Vad som händer nu

Nu är det Apples tur. De kan godkänna appen, ställa frågor eller vilja att jag ändrar något. Får jag ett nej rättar jag
det och skickar in den igen. Därför lovar jag inget datum.

När de säger ja släpps den inte av sig själv. Jag trycker på knappen, från telefonen förstås, och skriver här samma dag.

Vill du ställa en fråga eller berätta vad du skulle vilja testa på dig själv, skriv till novila@joeldenke.se.

Har du en Android-telefon behöver du inte vänta. Novila finns redan på
[Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=sv).
