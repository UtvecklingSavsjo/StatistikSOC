# Datakällor och API-kopplingar i StatistikSOC

**Inventering:** 2026-12-02, kodversion `e98d0f2`. Beskrivningen utgår från faktisk kod i [index.html](../index.html), [importskriptet](../scripts/update_socialstyrelsen.py) och [arbetsflödet](../.github/workflows/socialstyrelsen-monthly.yml). Uppgifter om ett historiskt uttags ursprung återges från dess inlagda metadata; det ursprungliga uttagsarbetet har inte återskapats för alla datamängder.

## Datakartan

```mermaid
flowchart TD
  K[Koladas API] --> B[Besökarens webbläsare]
  A[Platsbankens API och Historical Ads API] --> B
  S[Socialstyrelsens CSV-export] --> G[Dagligt jobb i GitHub Actions]
  G --> V[Kontroll av urval format perioder och värden]
  V --> J[data/socialstyrelsen-monthly.json]
  J --> H[Inbäddade månadsuppgifter i index.html]
  M[Manuellt uppdaterade uttag och antaganden] --> H
  H --> P[GitHub Pages]
  P --> B
```

Det finns tre nätverksanrop med `fetch` i sidans JavaScript: en gemensam Kolada-hämtare, aktuell jobbsökning och historisk jobbsökning. Övriga källnamn på sidan är inte egna direkta API-integrationer i denna version. Socialstyrelsens import körs separat på GitHub och använder Python/HTTPS.

## Förteckning per flik och del

| Flik eller del | Faktisk koppling och ursprung | Uppdatering i projektet | Kod eller datamängd |
|---|---|---|---|
| LSS | Kolada API v3. Kommunvärden samt enhetsvärden för de nyckeltal som har stöd för enhet. | Vid sidladdning, kommunbyte och enhetsval; svar återanvänds under besöket. | `dashboards.lss`, `loadUnits`, `updateCard`. |
| Ekonomiskt bistånd | Kolada API v3. Denna flik är skild från SoS-fliken. | Vid hämtning i webbläsaren. | `dashboards.ekonomi`. |
| Äldreomsorg | Kolada API v3; delar kan visas på enhetsnivå. | Vid hämtning i webbläsaren. | `dashboards.aldreomsorg`. |
| Hälso- och sjukvård | Kolada API v3, även trycksårsmått med koppling till Senior alert. | Vid hämtning i webbläsaren. Ingen separat Senior alert-integration finns. | `dashboards.halsa`, bland annat `N20580` och `N20582`. |
| SoS Äldreomsorg, kort och årsvisa jämförelser | Inlagda uttag från Socialstyrelsens äldreomsorgsstatistik. | Manuellt. Åren 2024 och 2025 är uttryckligen valda i visningskoden. | `socialstyrelsenComparisonData`. |
| SoS Äldreomsorg, årstrend | Separat inlagt uttag för Sävsjö. Årsserier 2014–2025. | Manuellt. | `socialstyrelsenTrendData`. |
| SoS Äldreomsorg, timgrupper | Inlagda uppgifter för Sävsjö, 2024 och 2025. Antal personer per timgrupp. | Manuellt. Diagramrubriken innebär inte en automatiskt hämtad tidsserie över årets månader. | `socialstyrelsenHomeCareHoursData`. |
| SoS Äldreomsorg, månadsutveckling hemtjänst | Socialstyrelsens CSV-export, Sävsjö, 65+, båda könen, totalt, antal. | Dagligt GitHub-jobb. | JSON `elderly_care` → `socialstyrelsenMonthlyData`. |
| SoS LSS | Inlagda uppgifter som anges komma från Socialstyrelsens Excelbilaga för LSS. | Manuellt. Årsjämförelse 2024/2025; mättidpunkt anges som 1 oktober. | `sosLssComparisonData`. |
| SoS hälso- och sjukvård | Inlagda uppgifter om patienter med KVÅ-kod. | Manuellt. Årsjämförelse 2024/2025. | `sosHslComparisonData`. |
| SoS ekonomiskt bistånd, kort och månadsdiagram | Socialstyrelsens CSV-export för länets kommuner och länet. | Dagligt GitHub-jobb; korten visar senaste månad för vald kommun. | JSON `economic_assistance` → `sosEkbMonthlyData`. |
| SoS ekonomiskt bistånd, jämförelsediagram | Separat inlagda årsuppgifter. | Manuellt. Diagrammet jämför 2025 med 2024 även när korten ovanför visar en senare månad. | `sosEkbComparisonData`. |
| Jämförelser | Kolada API v3 för det valda nyckeltalet och kommunurvalet. | Vid hämtning i webbläsaren. | `comparisonKpis`, `renderComparison`. |
| Kommundata | SCB-relaterade uppgifter via Kolada API v3. | Vid hämtning i webbläsaren. | `dashboards.kommundata`, befolkningsfunktionerna. |
| Kommundata, rikets befolkning i andelstabellen | Fast inlagt värde som anges komma från SCB. | Manuellt. Juli 2026, 10 613 531 invånare i denna kodversion. | `countryPoint` i `renderPopulationShares`. Ingen direkt SCB API-hämtning. |
| Ekonomi och resultat | Kolada API v3, 18 konfigurerade ekonomiska mått. | Vid hämtning i webbläsaren. | `economyResultKpis`. |
| Folkhälsa | Inlagda uttag som anges komma från Folkhälsomyndighetens FolkhälsoStudio/Nationella folkhälsoenkäten. | Manuellt. 11 indikatorer; senaste inlagda period 2021–2024. | `fohmData`. Ingen direkt FHM API-hämtning. |
| Lediga jobb, aktuella annonser | Platsbankens söktjänst hos Arbetsförmedlingen. | Vid hämtning i webbläsaren. | `JOB_SEARCH_URL`, `fetchJobSearch`, `getJobAreas`. |
| Lediga jobb, historik | Historical Ads API hos JobTech/Arbetsförmedlingen. | Vid hämtning i webbläsaren. Åtta år väljs utifrån aktuellt år. | `HISTORICAL_JOBS_URL`, `fetchJobTrend`. |
| Arbetslöshet | Inlagt uttag som anges komma från Arbetsförmedlingens statistik om inskrivna arbetslösa. | Manuellt. Sista inlagda månad augusti 2026, uttagsdatum 2026-09-17. | `afUnemploymentData`. Jobb-API:erna uppdaterar inte denna flik. |
| Brott | Sparat Kolada-baserat uttag med Brå-relaterade KPI:er; vissa antal omräknade från per 100 000 invånare. | Manuellt. Uttagsdatum 2026-09-23; huvudår 2025. | `braCrimeData`. Ingen direkt Brå API-hämtning. |
| Migration | Sparat Kolada-baserat uttag med migrations- och mottagningsmått. | Manuellt. Uttagsdatum 2026-09-23; huvudår 2025. | `migrationData`. Ingen direkt Migrationsverket API-hämtning. |
| Försäkringskassan | Sparat uttag som i metadata anges använda Kolada-mått om ohälsotal, låg ekonomisk standard och ekonomiskt bistånd. | Manuellt. Uttagsdatum 2026-09-23; flera visade mått avser 2024. | `fkData`. Ingen direkt Försäkringskassan API-hämtning. Äldre fältnamn som `vab` är inte en garanti för måttets innebörd. |
| Boende ÄO/LSS, äldreboende | Inlagt uttag från Boverkets bostadsmarknadsenkät enligt metadata. | Manuellt. BME 2026. | `bmeHousingData`. Ingen direkt Boverket API-hämtning. |
| Boende ÄO/LSS, LSS | Återanvänder Socialstyrelsens inlagda LSS-årsuppgifter. | Manuellt, genom samma årsdata som i SoS LSS. | `sosLssComparisonData`, `renderLssHousingDashboard`. Antal insatser är inte antal boendeenheter. |
| Välfärdsteknik simulator, scenarier | Blandning av Kolada API och inlagda SoS-årsvärden. | Kolada-delar vid hämtning; SoS-delar manuellt. | `simulatorScenarios`, `simulatorBasis`. |
| Välfärdsteknik simulator, kamera/robot/digitala besök | Användarens inmatning och fasta antaganden. | Omräkning vid inmatning; fasta antaganden ändras manuellt i koden. | `welfareTechAssumptions`. |

## Direkta API-kopplingar

### Kolada API v3

**Basadress:** `https://api.kolada.se/v3`

**Metod:** GET

**Körs av:** Besökarens webbläsare

**Autentisering i projektet:** Ingen API-nyckel eller Authorization-header skickas.

| Anrop som koden använder | Innehåll |
|---|---|
| `/ou?municipality={kommunid}` | Enheter i vald kommun. |
| `/data/municipality/{kommunid}/kpi/{kpiid}` | Nyckeltal på kommunnivå och historik. |
| `/oudata/kpi/{kpiid}/ou/{enhetsid}` | Nyckeltal på enhetsnivå för de kort som stödjer detta. |

Exempel på kommunanrop: [Sävsjös befolkning via N01951](https://api.kolada.se/v3/data/municipality/0684/kpi/N01951). För måttdefinition och annan metadata kan förvaltaren använda [Koladas API-dokumentation](https://www.kolada.se/om-oss/api/); kontrollera alltid KPI-koden, inte bara den förkortade visningsrubriken i dashboarden.

Kommun-ID är fyrställigt i Kolada, exempelvis `0684` för Sävsjö. Enhets-ID börjar på `V`. Enhetsväljaren begränsas till prefix `V25`, `V26`, `V29`, `V30` för LSS och `V21`, `V23` för äldreomsorg.

`fetchJson` återanvänder anrop i en `Map` i sidans minne. Misslyckade anrop tas bort ur cachen. Sidan filtrerar årsserier till 2018 och senare och väljer senaste tillgängliga punkt. Normalt efterfrågas kön `T` (totalt), med `M`/`K` för särskilda kort. **Nuvarande `valuesByYear` kan välja första tillgängliga könsvärde när totalvärde saknas**; detta är en kvalitetsbegränsning som bör granskas.

Det dagliga Socialstyrelsejobbet arkiverar inte Koladas API-svar. Ett historiskt API-värde kan därför ändras hos källan utan att det tidigare värdet finns i detta Git-repo. Internetåtkomst och att källan tillåter webbläsaranrop krävs.

Vid metadatakontrollen 2026-12-02 angav Kolada Senior Alerts TUFM-rapport som ursprung för `N20580` och `N20582`. Båda titlarna var markerade med `(-2025)`. Ett fungerande API-anrop innebär därför inte att samma kod kommer att få nya statistikår; förvaltaren behöver följa upp avslutade och ersatta mått. Metadata kan kontrolleras med [N20580](https://api.kolada.se/v3/kpi/N20580) och [N20582](https://api.kolada.se/v3/kpi/N20582).

### Aktuella platsannonser

**Adress:** `https://platsbanken-api.arbetsformedlingen.se/jobs/v1/search`

**Metod:** POST med `Content-Type: application/json`

**Autentisering i projektet:** Ingen API-nyckel skickas.

```json
{
  "maxRecords": 100,
  "startIndex": 0,
  "order": "pubdate-desc",
  "filters": [{"type": "municipality", "value": "<kommunens begrepps-ID>"}]
}
```

Kommunens begrepps-ID är inte samma sak som den fyrställiga kommunkoden. Mappningen ligger i `jobMunicipalities`. Vald kommun hämtar upp till 100 annonsobjekt. Höglandet och länet hämtar totalsvar med `maxRecords: 0`. Vanligaste yrken och listan över aktuella annonser bygger på de hämtade annonsobjekten och behöver därför inte omfatta alla annonser om fler än 100 finns.

Denna adress är den söktjänst som projektet faktiskt använder. Den ska inte utan verifiering likställas med ett annat API som också heter JobSearch. Om tjänsten ändras behöver dess gränssnitt och villkor kontrolleras före byte.

### Historiska platsannonser

**Adress:** `https://historical.api.jobtechdev.se/search`

**Metod:** GET

**Autentisering i projektet:** Ingen API-nyckel skickas.

Parametrar: `municipality` eller `region`, `published-after=ÅÅÅÅ-01-01`, `published-before=ÅÅÅÅ-12-31`, `limit=0`, `request-timeout=60`. För Höglandet skickas flera kommunparametrar. Ett anrop görs per år och område. Aktuellt år och sju tidigare år väljs, och innevarande år märks som hittills.

Koden läser `total.value` för annonser och `positions` för tjänster. Fältnamn och datumgränser behöver kontrolleras om tjänsten byts eller ändras. Jobbdelen använder `Promise.all`; ett fel i ett av uttagen kan göra att hela jobbfliken visar felmeddelande.

## Socialstyrelsens automatiska CSV-import

### Källadresser och teknisk metod

- Äldreomsorg: [sdb.socialstyrelsen.se/if_ald/](https://sdb.socialstyrelsen.se/if_ald/).
- Ekonomiskt bistånd: [sdb.socialstyrelsen.se/if_ekb_manad/val.aspx](https://sdb.socialstyrelsen.se/if_ekb_manad/val.aspx).

För varje export gör skriptet GET mot `val.aspx`, POST med urval till `resultat.aspx` och därefter POST mot resultatets CSV-exportkontroll. Tillfälliga cookies och formulärets färska dolda fält, bland annat `__VIEWSTATE`, hålls inom uttaget. Exportkontrollens namn hämtas ur det aktuella formuläret. Ingen inloggning eller sparad sessionscookie behövs.

Skriptet läser senaste två tillgängliga år ur fältet `AR` och uppdateringsdatum ur sidtexten. Det skickar alla tolv månader. Kommunerna anges utan inledande nolla i dessa formulär: `684` för Sävsjö. Jönköpings län begärs som `6` och lagras som `county` i projektet.

| Export | Viktiga urvalsparametrar | Resultat |
|---|---|---|
| Hemtjänst | `vPERIOD=1`, `vIND=2`, `vAGI=;3;`, `vKON=;3;`, `vMATT=;1;`, `vFOR=;0;`, region 684. | Antal personer, 65+, båda könen, totalt. |
| Biståndshushåll | `vTABELL=1`, mått 1–5, samtliga 13 kommuner och länet. | Hushåll, utbetalt bistånd tkr, barn, belopp per hushåll och per invånare. |
| Vuxna mottagare | `vTABELL=2`, `vMATT=;6;`, `vAGI=;99;`, `vKON=;3;`, samma geografiska urval. | Vuxna biståndsmottagare. |

Parameter-ID är bundna till nuvarande formulär och får inte tolkas som ett stabilt publicerat API-kontrakt.

### Validering och lagring

Importen kontrollerar rätt urval i rubrikerna, månads-/årskolumner, unika perioder, kända regioner och mått, förväntat antal rader och numeriska värden. Den avbryter om senaste publicerade period eller källans uppdateringsdatum oväntat går bakåt. Källfel kan provas genom testerna utan att skriva i produktionsdata.

`0` är ett giltigt nollvärde. `X`, `--`, dubbla mjuka bindestreck och `..` blir `null`. Ett oväntat värde eller format stoppar importen. Belopp i tkr behåller denna enhet. Mottagare inklusive barn beräknas bara när både vuxen- och barnvärdet finns.

Historik som inte längre följer med exporten behålls. En uttrycklig rättelse, inklusive en senare saknad/sekretessmarkerad cell, kan ersätta en tidigare uppgift för samma period. `months` sorteras så att årsskiften fungerar. Det är ingen uppskattning av ännu opublicerade månader.

`data/socialstyrelsen-monthly.json` innehåller `schema_version`, `checked_at`, `elderly_care` och `economic_assistance`. Där finns källans datum, senaste statistikperiod och värdena. `render_html` ersätter endast de två månadsdatakonstanterna och deras identifierade källnoter i `index.html`. Övriga manuella datamängder uppdateras inte av detta steg. Webbläsaren läser de inbäddade värdena; den hämtar inte JSON-filen separat.

Alla nätverksuttag och innehållskontroller görs före skrivning. Varje fil skrivs via en temporär fil och ersätts därefter. Det är inte en databastransaktion över flera filer; ett diskfel kan lämna en lokal arbetskopia inkonsekvent. GitHub-jobbet avbryter då före commit/push. `--check` kontrollerar att HTML och JSON överensstämmer.

### Daglig körning och publicering

Arbetsflödet körs enligt cron `23 5 * * *` (UTC), via `workflow_dispatch` och vid push till `main` som berör skriptet, tester eller arbetsflödet. Det använder Ubuntu-runner, Python 3.13 och endast standardbiblioteket. Låsta versioner av `actions/checkout` och `actions/setup-python` anges med commit-ID.

Steg: tester → import → `--check` → Git-commit/push vid ändring → Pages-byggbegäran. Jobbets timeout är 10 minuter. Samtidiga körningar serialiseras. HTTP-anrop har 30 sekunders timeout och vissa nätverksfel provas om upp till tre gånger. Ett avbrutet jobb provar inte på nytt i bakgrunden; nästa schemalagda eller manuella körning får försöka igen.

GitHub skapar en tillfällig `GITHUB_TOKEN` för jobbet. Workflow-permissionerna är `contents: write` för att spara filer och `pages: write` för att begära publicering. Detta är inte en separat lagrad API-nyckel. Inga nya repo-secrets används.

Pages är konfigurerat för publicering från `main`, katalog `/`, byggtyp `legacy`. Jobbet anropar `POST /repos/{owner}/{repo}/pages/builds`. Det behövs eftersom en push med `GITHUB_TOKEN` inte i sig startar en Pages-byggning. API-svaret kan vara `queued`; kontrollera den separata Pages-byggningen för slutligt resultat. Se [GitHubs dokumentation om GITHUB_TOKEN](https://docs.github.com/en/actions/concepts/security/github_token) och [Pages-byggningar](https://docs.github.com/en/rest/pages/pages#request-a-github-pages-build).

## Sparade uttag och beräknade värden

### Ursprungsuppgift är inte samma sak som transport

SCB är ursprung för flera befolkningsmått, men sidans kommunvärden hämtas via Kolada. Senior alert förekommer som ursprung för trycksårsmått, men det finns ingen separat Senior alert-hämtare. Brott och migration anger Kolada i sparade metadata, även om sidans introduktion hänvisar till Brå respektive Migrationsverket. Dessa skillnader ska beaktas när data återanvänds eller källhänvisas.

`snapshotDate` beskriver det inlagda uttaget och är inte automatiskt källans senaste publiceringsdatum. Text som säger ”Kolada API v3” inuti `fkData`, `migrationData` eller `braCrimeData` innebär inte att just den fliken gör ett nytt API-anrop.

### Beräkningar att känna till

- Höglandet avser Aneby, Eksjö, Nässjö, Sävsjö, Tranås och Vetlanda. Länet avser samtliga 13 kommuner i Jönköpings län.
- Äldreomsorgens SoS-antal summeras för Höglandet; andelar visas som ovägda medelvärden av tillgängliga kommunvärden.
- Folkhälsans Höglandsvärden beräknas också som ovägda medelvärden. Flerårsperioder i FHM-uttaget ska inte beskrivas som ett enskilt års utfall.
- Ekonomiskt bistånd använder direkt källvärde för kommun/län när det finns. För Höglandet summeras antal och belopp; belopp per hushåll och per invånare beräknas som ovägda medelvärden av tillgängliga kommunvärden. Detta är inte samma sak som kvoten mellan regionens totalbelopp och dess totala nämnare.
- Brottens inlagda antal anges vara omräknade från KPI per 100 000 invånare med befolkning `N01951`. Det kan ge avrundningsskillnader jämfört med ett direkt originaluttag. Omräkningsarbetet ligger inte i ett separat reproducerbart importskript i repot.
- Kommun- och länsbefolkning i andelstabellen bygger på Kolada medan rikets nämnare är en manuellt inlagd månadsuppgift. Referensperioderna kan därmed skilja sig.
- Simulatorn för särskilt boende kombinerar manuellt SoS-antal för 2025 med senaste Kolada-styckkostnad. Simulatorn för ekonomiskt bistånd räknar styckkostnad från manuella SoS-årsvärden för 2025. Månadshämtningen ersätter inte dessa årsunderlag.
- Välfärdsteknikens fasta antaganden är basår 2026, restid 3 min/km, fysisk tillsyn 8 min, läkemedelsbesök 15 min, digital tillsyn 1 min, fast tid för digitalt ersatta hembesök 3 min, lönefaktor 1,4 och 160 arbetstimmar/månad. Övriga indata kommer från formulären. Basåret och antagandena behöver förvaltas manuellt.

## Vad som inte har fastställts

Originaluttag och fullständig omräkningslogik saknas för flera historiska sparade datamängder. Dokumentationen ska därför användas för att identifiera dem och bygga en tydligare uttagsrutin, inte som ett intyg om fullständig spårbarhet till varje ursprunglig cell.

Aktuella avvikelser i årsstatistik och visningslogik listas i [Överlämningsguiden](overlamning.md#kända-brister-som-följer-med-överlämningen). För samtliga manuella uppdateringar bör källfil/uttag, urval, definition, enhet, referensperiod, uttagsdatum och granskare sparas.
