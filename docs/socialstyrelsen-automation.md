# Automatisk månadsstatistik från Socialstyrelsen

## Beslut och avgränsning

Användaren har godkänt att det testade CSV-uttaget byggs in med daglig körning i GitHub. Befintlig arbetskopia återanvänds med en arbetsgren. Lösningen använder Python 3.13 och standardbiblioteket, utan inloggning hos Socialstyrelsen. Ingen extern drift eller databas behövs.

Månadsdiagrammet för hemtjänst behåller sitt befintliga urval: Sävsjö, 65+, båda könen, totalt. Ekonomiskt bistånd hämtas för länets 13 kommuner och länet. Årsstatistik och andra statistikleverantörer ingår inte i denna ändring.

## Lösning

1. Läs källornas formulär för senaste tillgängliga år, källans uppdateringsdatum och färska formulärfält. Hämta senaste två tillgängliga år, alla månader.
2. Skicka urval och begär CSV-exporten över HTTPS. Validera kommuner, mått, perioder, enheter och värden. Bevara sekretess och saknade uppgifter som null; noll är ett eget giltigt värde.
3. Slå ihop med tidigare sparad historik i `data/socialstyrelsen-monthly.json`. Äldre rättelser från källan får slå igenom; historik utanför källans rullande fönster sparas. Stoppa om källan oväntat backar i senaste period.
4. Generera månadsdata och källnoter i `index.html`. Den äldre adressen `dashboard_index.html` omdirigeras till samma dashboard för att undvika två olika månadsserier. Ingen hämtning direkt från besökarens webbläsare krävs; index.html fungerar även som fristående kopia.
5. GitHub Actions testar och kör importen dagligen kl. 05:23 UTC samt manuellt och vid relevanta kodändringar. Vid fel publiceras inget. Senast kontrollerad dag sparas, så ett oförändrat men kontrollerat uttag syns. Körning samma dag med samma källdata är oförändrande.
6. Jobbet committar godkända filer till main och begär uttryckligen en ny Pages-byggning. Det behövs eftersom GITHUB_TOKEN-committar inte automatiskt startar den befintliga Pages-publiceringen från main.

## Kontroller och genomförande

- [x] Skriv tester för faktiska exportfiler, nytt år, saknade/sekretessmarkerade värden, oväntat format, bevarad historik och rättelser, utebliven skrivning vid källfel och konsekventa HTML-filer. Kör dem röda innan implementation.
- [x] Implementera hämtare, parser, validering och generering; kör hela testsamlingen.
- [x] Lägg till dagligt arbetsflöde, dokumentation och initiala uppdaterade data. Verifiera ett verkligt uttag och oförändrande omkörning.
- [x] Kontrollera publicerad dashboard i webbläsare. Granska ändringarna, pusha till main, följ första GitHub-körningen och verifiera att nya månader syns på den publicerade sidan.

## Drift

Exportformuläret är inte ett dokumenterat API och kan förändras. Importen ska då misslyckas tydligt i Actions och lämna publicerade värden kvar. GitHubs vanliga notifieringar för misslyckade körningar används. Inga nya hemligheter behövs. Nya månadsuppgifter kan ha eftersläpning eller saknas för en enskild kommun.

## Verifierat 2026-12-02

Åtta automatiska tester godkända. Verkligt uttag och oförändrande omkörning kontrollerade. Separat kodgranskning utan viktiga fynd. Första GitHub-körningen godkänd inklusive hämtning och Pages-byggbegäran: https://github.com/UtvecklingSavsjo/StatistikSOC/actions/runs/46897109646. Publicerad sida kontrollerad i webbläsare: september 2026 för hemtjänst (358 personer) och oktober 2026 för ekonomiskt bistånd (1 111 tkr, 116 hushåll, 185 mottagare). Inga JavaScript-fel observerade vid kontrollen.
