title: Novila för iPhone är inskickad till Apple
date: 2026-12-25
description: Novila för iPhone ligger hos Apple för granskning. Vad appen gör, hur Compose Multiplatform låter två telefoner dela samma app, och hur man testar på iPhone utan en Mac.
---
"iPhone-vänner, jag har inte glömt er." Så skrev jag när Novila visades upp på Product Hunt i början av december. På
juldagen skickade jag in iPhone-appen till Apple.

Den går inte att ladda ner än. Först ska Apple granska den, och sedan släpper jag den i App Store. Men appen är byggd,
provad på riktiga iPhones och inskickad. Så här är den.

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

## Samma app, två telefoner

Nu till det som är roligt om du undrar hur sådant här byggs.

Vanligtvis skriver man en app två gånger: en gång i Kotlin för Android och en gång i Swift för iPhone. Två appar att
bygga, testa och hålla lika. Novila är i stället till största delen en enda app, med två olika ramar.

![Hur Novila är byggd: en delad del i mitten, med en Android-ram och en iPhone-ram](how-shared-sv.webp)

- **Kotlin Multiplatform delar tänkandet.** Allt som räknar och bestämmer, som experimentens lottning, träningsplanen
  och din sömn, är samma kod på båda telefonerna. Samma dagar ger samma svar.
- **Compose Multiplatform delar det du ser.** Compose är Androids sätt att bygga skärmar: man beskriver hur skärmen ska
  se ut, och Compose ritar den. Med Compose Multiplatform kan samma beskrivning ritas på iPhone. Korten, diagrammen och
  figuren som visar övningarna är alltså inte kopior. De är samma.
- **SwiftUI är ramen.** Flikraden, svepet tillbaka och vibrationerna är Apples egna. Compose ritar allt själv, så det
  kan inte göra Apples riktiga glas. Därför får Apple göra det Apple gör bäst.

I siffror är det drygt 70 000 rader kod som båda telefonerna delar. Drygt 9 000 rader finns bara för iPhone, och knappt
2 000 av dem är Swift. Tomma rader, kommentarer och tester är inte medräknade.

Det finns ett pris. Appen blir några megabyte större, och två sätt att bygga skärmar möts i varje kant. Men när jag
rättar något i sömnloggen blir det rättat på båda telefonerna samtidigt. Det är värt mycket när man är ensam.

## Vägarna jag valde bort

Compose Multiplatform var inte det enda sättet. Två andra låg länge på bordet.

### Allt i SwiftUI

Det är Apples eget sätt, och det som ger mest iPhone-känsla. Allt nytt från Apple fungerar från första dagen, och appen
blir mindre.

Men varje skärm hade behövt skrivas en gång till, och sedan hållas lika för alltid. Bara skärmarna är nästan 50 000 rader.
Och Swift-koden till en iPhone-app kan jag bara bygga och prova på en Mac. Varje liten ändring hade fått vänta på en
Mac i molnet, i stället för att testas direkt där koden skrivs.

Så SwiftUI fick bli ramen, inte hela huset. Och det var reservplanen om provet med Sömn inte hade hållit.

### Rust med UniFFI

Rust är ett snabbt och strikt språk som fungerar på båda telefonerna. [UniFFI](https://mozilla.github.io/uniffi-rs/),
från Mozilla, bygger bryggan så att både Kotlin och Swift kan anropa samma Rust-kod. Tanken var en gemensam kärna i
Rust, med en egen app runt den på varje telefon. Den lockade länge.

Tre saker fällde den:

- **Skärmarna delas inte.** UniFFI delar det som räknar, inte det du ser. Alla skärmar hade ändå behövt skrivas två
  gånger, och det är där det mesta av jobbet finns.
- **Logiken fanns redan, i Kotlin.** Den var skriven och testad. Att flytta den till Rust hade varit att skriva om något
  som fungerade.
- **En brygga till att sköta.** Tre språk i stället för två, och en gräns mellan dem där fel kan gömma sig. iPhone-sidan
  hade fortfarande krävt en Mac för att testas.

Rust är snabbt, men Novila räknar på dina dagar, inte på miljontals saker i sekunden. Farten var aldrig problemet.

### Därför Compose Multiplatform

Koden var redan i Kotlin och skärmarna redan i Compose, så det mesta kunde flyttas i stället för att skrivas om. Det var
också det enda av de tre som delar både det som tänker och det du ser. För ett stort team med en iPhone-grupp hade
svaret kunnat bli ett annat. För en person med en telefon var det rätt.

## Varför Revyl?

iPhone-appar kan bara byggas på en Mac, och jag har ingen. Jag utvecklar från min Android-telefon, och koden skrivs i
molnet på datorer med Linux. De kan bygga nästan allt i Novila, men inte själva iPhone-appen.

[Revyl](https://revyl.com) fyller det hålet. Där finns Mac-datorer i molnet som bygger appen, och en iPhone-simulator
som startar den. Jag får en länk, öppnar den i telefonens webbläsare och ser appen köra. Jag kan trycka, svepa och titta,
på en iPhone som inte finns, från en telefon som är en Android.

Det går också att be om saker med vanliga ord, som "öppna Sömn och logga en natt", och få tillbaka en bild av vad som
hände. Skärmbilderna av appen till App Store är tagna där.

Det var också där hela idén avgjordes. Innan jag flyttade alla skärmar provade vi en enda, Sömn, i en iPhone-ram. Hade
den inte känts rätt hade det blivit SwiftUI överallt.

## Så testas den

Jag använder inte Revyl för varje liten ändring. Det tar tid och kostar pengar. Regeln är i stället att så lite som
möjligt ska behöva en Mac för att bevisas:

- **Först logiken.** Novila har runt 3 500 tester, och de flesta behöver ingen telefon alls. De kontrollerar till
  exempel att ett experiment med för få nätter säger just det.
- **Sedan utseendet.** Nästan 600 sparade bilder visar hur skärmarna ska se ut. Ändras något syns skillnaden direkt.
  Eftersom skärmarna är delade hjälper bilderna iPhone också.
- **Sedan att inget glömts.** Ett test går igenom varje skärm på Android och säger ifrån om den saknas på iPhone.
- **Till sist det som bara iPhone kan svara på.** Widgeten, Dynamic Island och svepen provas i Revyl, och känslan i
  handen på en riktig telefon.

Ett favoritfel: figuren som visar övningarna blev alldeles svart på iPhone. På Android såg den helt rätt ut. De två
telefonerna blandade färger på olika sätt, och på iPhone blev allt gånger svart. När felet var hittat skrev vi ett test
som ritar figuren på samma sätt som iPhone gör. Nu märks det utan en iPhone, om det skulle hända igen.

Hela resan dit finns i [En iPhone-app utan Mac](https://novila.app/sv/blogg/iphone-without-a-mac/).

## Din data stannar hos dig

Löftet är detsamma som på Android. Inget konto, ingen reklam och inga analysverktyg. Det du loggar ligger krypterat i
din iPhone, och Novila har ingen kod som ansluter till internet. Det Novila läser från Apple Hälsa hamnar aldrig i
iCloud.

Du kan spara en egen kopia när du vill, och radera allt när du vill. Kopian fungerar dessutom mellan Android och iPhone,
så byter du telefon kan du ta med dig dina dagar.

## Vad som händer nu

Apple går igenom appen. De kan ha frågor eller vilja att jag ändrar något, så jag lovar inget datum.

Jag skriver här den dag den går att ladda ner. Vill du ställa en fråga eller berätta vad du skulle vilja testa på dig
själv, skriv till novila@joeldenke.se.

Har du en Android-telefon behöver du inte vänta. Novila finns redan på
[Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=sv).
