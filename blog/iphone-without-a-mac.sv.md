title: En iPhone-app utan Mac
date: 2026-12-14
description: Novila finns på Android. Nu finns iPhone-appen i TestFlight, byggd från samma telefon, utan en egen Mac. Så gick resan, med Kotlin Multiplatform, SwiftUI och Revyls Mac-datorer i molnet.
---
Novila byggdes från min telefon, och den telefonen är en Android. Ändå frågade folk tidigt: kommer den till iPhone? Svaret
är ja, och den första versionen finns nu i TestFlight. Det här är berättelsen om hur man bygger en iPhone-app utan att äga en Mac.

## Problemet

En iPhone-app kan bara byggas på en Mac. Jag har ingen, och jag utvecklar från mobilen. Sessionerna i molnet där
[Claude Code](https://claude.com/product/claude-code) skriver koden kör Linux, och där kan Swift inte ens kompileras.

Så frågan var inte bara *hur* appen skulle se ut på iPhone, utan hur mycket som över huvud taget kunde byggas och
testas utan en Mac.

## Tre vägar

Den första vägen var den klassiska: en helt egen iPhone-app i Swift, där allt byggs en gång till. Det ger mest
iPhone-känsla, men också två appar att bygga, testa och hålla i takt, för alltid. För ett projekt som byggs på kvällar
och helger var det inte värt det.

Sedan funderade jag länge på två sätt att dela koden. Det ena var Rust: skriva kärnan en gång och nå den från både Kotlin och
Swift via [UniFFI](https://mozilla.github.io/uniffi-rs/), som genererar bryggan mellan språken. Det andra var Compose
Multiplatform, där Kotlin-koden Novila redan har körs på båda.

Rust hade gett en snygg, snabb kärna, men skärmarna hade fortfarande behövt skrivas två gånger, och varje bit på
iPhone-sidan hade krävt en Mac för att ens testas. Det är svårt att få till testning när man inte äger en dator eller en
iPhone. Det fällde avgörandet.

Dessutom var marken redan förberedd. Redan medan Novila bara fanns på Android byggde jag modulerna med Kotlin
Multiplatform i åtanke, och valde AndroidX-bibliotek som stöder det: Room för dagboken, DataStore för inställningarna
och ViewModel och livscykeln från Jetpack. När det var dags för iPhone behövde koden mest flytta, inte skrivas om.

## Beslutet: dela allt som går

Novila är skrivet i Kotlin. Med Kotlin Multiplatform kan samma kod köras på både Android och iPhone, och med Compose
Multiplatform även samma skärmar. Det blev grunden:

- **Logiken delas.** Allt som räknar ut sömn, träning, återhämtning och vanor är samma kod på båda telefonerna, testad på
  samma sätt.
- **Skärmarna delas.** Korten, diagrammen och scenerna ritas av samma kod. Idag, Träning, Sömn, Mat, andningen,
  introduktionen och inställningarna är alla delade.
- **Ramen är äkta iPhone.** Flikraden, navigeringen, textfälten och vibrationerna är SwiftUI, så appen känns som en
  iPhone-app och får iOS-glaset där det hör hemma.
- **Det som bara finns på iPhone är Swift.** Widgeten, Live Activities, Apple Hälsa, Siri och Genvägar.

Att skriva om varje skärm i SwiftUI fanns kvar som reserv. Men gränssnittet är runt 54 000 rader, och allt som bara
finns i Swift kan bara bevisas på en Mac. Priset
för att dela är en något större app, och det tog jag.

## Testet som avgjorde

Innan något byggdes på riktigt gjorde vi ett prov: Sömn-fliken, delad, inuti en SwiftUI-ram. Om den inte kändes rätt
skulle hela planen bytas mot SwiftUI överallt.

Provet kördes den 5 december på en iPhone-simulator i [Revyl](https://revyl.com)s Mac-datorer i molnet. Jag såg
inspelningen i telefonen och bestämde: det här håller. Två dagar senare startade hela appen för första gången, med
introduktionen på svenska, fyra flikar och navigering fram och tillbaka.

![Novilas introduktion på iPhone, inspelad i Revyl](images/iphone-intro.webp)

## Så byggs den utan Mac

Pusselbiten som saknades kom från [Hive](https://hive.codes). Där fick jag tipset om Revyl, och Revyl är integrerat i
Hive. Det fungerade direkt: nu kan jag bygga iPhone-appen och köra den både i en simulator och på en riktig iPhone i
molnet, från min telefon.

Arbetet delas mellan två sorters maskiner:

- **Linux i molnet** skriver koden, kör testerna för den delade logiken och kontrollerar att Kotlin-koden för iPhone
  kompilerar. Det är där nästan allt händer.
- **Revyls Mac-datorer** bygger iPhone-appen och kör den i en simulator eller på en riktig iPhone. Jag ser och styr den i telefonens webbläsare.
  De används bara när något på iPhone behöver bevisas, inte för varje ändring.

Ju mer som är delat, desto mer kan bevisas på Linux, och desto mer sällan behövs en Mac.

## Det som bråkade

En del gick på första försöket. Annat inte.

- **Widgeten fick för lite minne.** En iPhone-widget får runt 30 MB, för lite för den delade koden med sina skärmar.
  Lösningen: appen skriver en krypterad sammanfattning som widgeten bara läser. Den rör aldrig databasen.
- **Introduktionen tog aldrig slut.** Ett osignerat simulatorbygge fick inte använda nyckelringen, så inget sparades.
  Att signera bygget löste det.
- **En figur blev helt svart.** Ett blandningsläge som fungerade på Android multiplicerade färgerna till svart på
  iPhone. Nu skyddar ett test mot att det händer igen.
- **Apple Hälsa säger inte nej.** Om du stänger av en datatyp ser appen bara att det inte finns något, aldrig att du
  sagt nej. Appen fick lära sig att tystnad inte betyder något fel.
- **Allt finns inte på iPhone.** Det finns inget sätt för en app att läsa Klockans alarm eller slå på ett fokusläge,
  så de funktionerna från Android finns helt enkelt inte där, och appen säger det.

Varje sådant misstag rättades och gjordes omöjligt i samma ändring, precis som på Android.

## iPhone på riktigt

Det mesta som gör en app hemma på iPhone är nu på plats: påminnelser, läsning från Apple Hälsa, en widget och
reglage i Kontrollcenter, Siri och Genvägar, kalendern, och Live Activities för styrkepass, andning och recept, så att
passet syns på låsskärmen och i Dynamic Island.

Och samma löfte som på Android: din data stannar på din telefon. Appen samlar inget, skickar inget och har ingen AI.

![Idag-fliken i Novila på iPhone, med flikraden i SwiftUI, inspelad i Revyl](images/iphone-today.webp)

## Var det står nu

Apple-kontot, appens plats i App Store Connect, texterna och integritetsuppgifterna är klara. Och det första
riktiga bygget är färdigt i TestFlight, signerat och uppladdat från en Mac i molnet, utan att jag rört en Mac. Nu får de första testarna prova den på
sina egna iPhones och säga hur vibrationerna, VoiceOver och studsen när man scrollar känns i handen.

Jag skriver här när den finns att prova. Tills dess finns Novila på
[Google Play](https://play.google.com/store/apps/details?id=se.novila&hl=sv).
