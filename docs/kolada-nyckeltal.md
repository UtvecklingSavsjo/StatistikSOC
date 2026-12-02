# Koladas nyckeltal och visningsrubriker

Inventerat 2026-12-02 från konfigurationerna i `index.html`, kodversion `e98d0f2`. Förteckningen är dokumentation vid överlämningen och uppdateras inte av det dagliga Socialstyrelsejobbet.

KPI-koden identifierar måttet. Rubrikerna nedan är dashboardens visningsnamn, inte en ersättning för Koladas fullständiga definition, enhet, nämnare eller referenstidpunkt. Kontrollera metadata i [Koladas API-dokumentation](https://www.kolada.se/om-oss/api/) vid tolkning eller ändring.

För data använder sidan `GET https://api.kolada.se/v3/data/municipality/{kommunid}/kpi/{kpiid}`. Enhetsvärden använder `/oudata/kpi/{kpiid}/ou/{enhetsid}` när det aktuella kortet stödjer enhetsval.

## LSS

Konfiguration `dashboards.lss`, 9 kort.

| KPI | Visningsrubrik | Presentation | Enhetsval |
|---|---|---|---|
| `U28658` | Daglig verksamhet LSS - all personal förstår brukaren | Procent | Ja |
| `U33950` | Daglig verksamhet LSS - svarsfrekvens | Procent | Ja |
| `N28033` | Bruttokostnad lokaler funktionsnedsättning LSS | Kronor | Nej |
| `N28801` | Personer med boende enligt LSS | Numeriskt värde | Nej |
| `N28804` | Personer med daglig verksamhet enligt LSS | Numeriskt värde | Nej |
| `N28892` | Invånare med insatser enligt LSS per 10 000 invånare | Numeriskt värde | Nej |
| `N28012` | Kostnad LSS-boende | Kronor | Nej |
| `N28015` | Kostnad daglig verksamhet LSS per brukare | Kronor | Nej |
| `U28414` | Utredningstid LSS-insats | Numeriskt värde | Nej |

## Ekonomiskt bistånd

Konfiguration `dashboards.ekonomi`, 7 kort.

| KPI | Visningsrubrik | Presentation | Enhetsval |
|---|---|---|---|
| `N31814` | Långvarigt ekonomiskt bistånd | Procent | Nej |
| `N31872` | Unga vuxna med ekonomiskt bistånd | Procent | Nej |
| `N31816` | Långvarigt bistånd av befolkningen | Procent | Nej |
| `N31848` | Biståndsmottagare ekonomiskt bistånd totalt | Numeriskt värde | Nej |
| `N31824` | Biståndsmottagare ekonomiskt bistånd 18+ år | Numeriskt värde | Nej |
| `N31836` | Biståndsmottagare ekonomiskt bistånd 0-17 år | Numeriskt värde | Nej |
| `U31809` | Barn i familjer med långvarigt ekonomiskt bistånd | Procent | Nej |

## Äldreomsorg

Konfiguration `dashboards.aldreomsorg`, 9 kort.

| KPI | Visningsrubrik | Presentation | Enhetsval |
|---|---|---|---|
| `U21468` | Brukarbedömning hemtjänst - helhetssyn | Procent | Ja |
| `U23471` | Brukarbedömning särskilt boende - helhetssyn | Procent | Ja |
| `U21505` | Hemtjänst - mycket eller ganska trygga | Procent | Ja |
| `N21702` | Hemtjänsttagare 65+ i ordinärt boende | Numeriskt värde | Nej |
| `N20891` | Invånare 65+ med hemtjänst eller särskilt boende | Procent | Nej |
| `N21006` | Kostnad hemtjänst per hemtjänsttagare | Kronor | Nej |
| `N23009` | Kostnad särskilt boende per brukare | Kronor | Nej |
| `U21401` | Personalkontinuitet i hemtjänst | Numeriskt värde | Nej |
| `U23401` | Väntetid till särskilt boende | Numeriskt värde | Nej |

## Hälso och sjukvård

Konfiguration `dashboards.halsa`, 24 kort.

| KPI | Visningsrubrik | Presentation | Enhetsval |
|---|---|---|---|
| `N20402` | Fallskador bland personer 80+ | Numeriskt värde | Nej |
| `N21701` | Invånare 65+ med hemtjänst | Procent | Nej |
| `N20036` | Årsarbetare, kommunalt anställda sjuksköterskor | Numeriskt värde | Nej |
| `N20434` | Fallskador 80+, vårdtillfällen per 100 000 invånare | Numeriskt värde | Nej |
| `N20030` | Månadsavlönade kommunalt anställda sjuksköterskor | Numeriskt värde | Nej |
| `N25893` | Invånare 0-64 år med kommunal HSL | Procent | Nej |
| `U07344` | Digital signering av HSL-åtgärder, nivå 0-2 | Numeriskt värde | Nej |
| `U07345` | Läkemedelsfördelare tillgängligt i kommunal HSL, nivå 0-2 | Numeriskt värde | Nej |
| `U07346` | Digitala medicinskåp tillgängliga i kommunal HSL, nivå 0-2 | Numeriskt värde | Nej |
| `U07356` | Mobil dokumentation för legitimerad HSL-personal, nivå 0-2 | Numeriskt värde | Nej |
| `N21605` | Hemtjänst: rutin läkemedelsgenomgång med regionen | Procent | Nej |
| `N21606` | Hemtjänst: läkemedelsgenomgång med dokumenterad delaktighet | Procent | Nej |
| `N23586` | SÄBO: rutin läkemedelsgenomgång | Procent | Nej |
| `N23587` | SÄBO: läkemedelsgenomgång med samverkan | Procent | Nej |
| `U23568` | SÄBO: rutin vid misstänkt läkemedelsberoende | Procent | Nej |
| `U23572` | SÄBO: schemalagda möten med sjuksköterska | Procent | Nej |
| `U23571` | SÄBO: rutin för vårdplanering i samverkan | Procent | Nej |
| `U23453` | SÄBO: följsamhet hygienrutiner och klädregler | Procent | Nej |
| `U23454` | SÄBO: följsamhet basala hygienrutiner | Procent | Nej |
| `N20580` | Äldre med trycksår, alla enhetstyper | Procent | Nej |
| `N20582` | Äldre med trycksår, vård- och omsorgsenhet | Procent | Nej |
| `U23418` | SÄBO: risk för trycksår med tryckutjämnande underlag | Procent | Nej |
| `N20001` | Kostnad äldre och funktionsnedsättning per invånare | Kronor | Nej |
| `N20011` | Nettokostnad äldre och funktionsnedsättning per invånare | Kronor | Nej |

## Kommundata

Konfiguration `dashboards.kommundata`, 14 kort.

| KPI | Visningsrubrik | Presentation | Enhetsval |
|---|---|---|---|
| `N01951` | Invånare totalt | Numeriskt värde, kön T | Nej |
| `N01951` | Invånare män | Numeriskt värde, kön M | Nej |
| `N01951` | Invånare kvinnor | Numeriskt värde, kön K | Nej |
| `N01919` | Invånare 0-19 år | Numeriskt värde | Nej |
| `N01955` | Invånare 20-64 år | Numeriskt värde | Nej |
| `N01938` | Invånare 65+ | Numeriskt värde | Nej |
| `N01957` | Invånare 80+ | Numeriskt värde | Nej |
| `N02012` | Befolkningsförändring sedan föregående år | Numeriskt värde | Nej |
| `N01801` | Inflyttade till kommunen | Numeriskt värde | Nej |
| `N01802` | Utflyttade från kommunen | Numeriskt värde | Nej |
| `N01800` | Flyttnetto | Numeriskt värde | Nej |
| `N01804` | Födda | Numeriskt värde | Nej |
| `N01805` | Döda | Numeriskt värde | Nej |
| `N01803` | Födelsenetto | Numeriskt värde | Nej |

## Ekonomi och resultat

Konfiguration `economyResultKpis`, 18 mått. Hämtas via Kolada när sidan hämtar data.

| KPI | Visningsrubrik | Grupp | Presentation |
|---|---|---|---|
| `N03007` | Årets resultat | Resultat | Kronor/inv |
| `N03102` | Resultatandel | Resultat | Procent |
| `N03139` | Balanskravsresultat | Resultat | Kronor/inv |
| `N03153` | Ej återställt balanskrav | Resultat | Kronor/inv |
| `N03002` | Soliditet inkl. pension | Ekonomisk ställning | Procent |
| `N03106` | Soliditet kommun | Ekonomisk ställning | Procent |
| `N03040` | Skulder totalt | Ekonomisk ställning | Kronor/inv |
| `N03046` | Långfristiga skulder | Ekonomisk ställning | Kronor/inv |
| `N03103` | Självfinansiering investeringar | Investeringar | Procent |
| `N03132` | Nettoinvesteringar | Investeringar | Kronor/inv |
| `N03148` | Investeringsutgifter | Investeringar | Kronor/inv |
| `N03011` | Verksamhetens nettokostnader | Drift och intäktsbas | Kronor/inv |
| `N03100` | Nettokostnad av skatt/bidrag | Drift och intäktsbas | Procent |
| `N03009` | Statsbidrag och utjämning | Drift och intäktsbas | Kronor/inv |
| `N00900` | Skattesats totalt | Drift och intäktsbas | Procent |
| `N00901` | Skattesats kommun | Drift och intäktsbas | Procent |
| `N00903` | Skattekraft | Drift och intäktsbas | Kronor/inv |
| `N00904` | Skattekraft mot riket | Drift och intäktsbas | Procent |

## Kommundatas kompletterande beräkningar

Befolkningsförändringens orsaker, åldersgrupper, försörjningskvot och befolkningspyramid använder fler urval av Kolada-mått. Nedan återges kompletterande konfigurationer. `N01951` används också som befolkningsnämnare för flera andelar.

| Konfiguration | KPI | Visningsrubrik |
|---|---|---|
| `populationDriverKpis` | `N01800` | Flyttnetto |
| `populationDriverKpis` | `N01803` | Födelsenetto |
| `ageHighlights` | `N01919` | 0-19 år |
| `ageHighlights` | `N01955` | 20-64 år |
| `ageHighlights` | `N01938` | 65+ |
| `ageHighlights` | `N01957` | 80+ |
| `ageComposition` | `N01919` | 0-19 |
| `ageComposition` | `N01955` | 20-64 |
| `ageComposition` | `N01956` | 65-79 |
| `ageComposition` | `N01957` | 80+ |
| `pyramidGroups` | `N01944` | 85+ |
| `pyramidGroups` | `N01943` | 80-84 |
| `pyramidGroups` | `N01942` | 75-79 |
| `pyramidGroups` | `N01941` | 70-74 |
| `pyramidGroups` | `N01940` | 65-69 |
| `pyramidGroups` | `N01981` | 55-64 |
| `pyramidGroups` | `N01980` | 45-54 |
| `pyramidGroups` | `N01979` | 35-44 |
| `pyramidGroups` | `N01978` | 25-34 |
| `pyramidGroups` | `N01977` | 20-24 |
| `pyramidGroups` | `N01954` | 16-19 |
| `pyramidGroups` | `N01953` | 6-15 |
| `pyramidGroups` | `N01952` | 0-5 |

## Simulatorns API-koder

| Scenario | Volym | Styckkostnad |
|---|---|---|
| Hemtjänst | Kolada `N21702` | Kolada `N21006` |
| Särskilt boende | Manuellt SoS-årsantal 2025, indikator 4 | Kolada `N23009` |
| LSS daglig verksamhet | Kolada `N28804` | Kolada `N28015` |
| Ekonomiskt bistånd | Manuellt SoS-årsantal 2025 | Härleds från manuellt SoS-årsbelopp 2025 och mottagarantal |

Särskilt boende kan kombinera olika mätår för volym och kostnad. Kontrollera underlagens referensperioder innan simulatorresultatet används. Kamera-, robot- och besökskalkylerna använder formulärvärden och `welfareTechAssumptions`, inte egna externa API:er.

## Andra datamängder som inte är aktiva Kolada-anrop

Vid kontroll av Koladas metadata 2026-12-02 var trycksårsmåtten `N20580` och `N20582` markerade med `(-2025)` i källans titlar. Koder som avslutas eller ersätts behöver förvaltas även när API-hämtningen fungerar tekniskt.

`braCrimeData`, `migrationData` och `fkData` anger Kolada i sina sparade metadata men uppdateras manuellt i den aktuella versionen. De omfattas inte av listan över aktiva anrop ovan. För alla skillnader mellan ursprungskälla och faktisk transport, se [Datakällor och API-kopplingar](datakallor-och-api.md).

## Manuellt inlagda folkhälsoindikatorer

Dessa 11 indikatorer hämtas inte med Kolada-API:et. Tabellen tas med för att tydliggöra att även de namngivna myndighetsmåtten är ett sparat uttag i `fohmData`. Datum är metadata i den inlagda datamängden.

| Visningsrubrik | Inlagd senaste period | Inlagt uppdateringsdatum |
|---|---|---|
| Bra allmän hälsa | 2021-2024 | 2024-12-19 |
| Gott psykiskt välbefinnande | 2021-2024 | 2024-12-09 |
| Stressad | 2021-2024 | 2024-12-09 |
| Ängslan, oro eller ångest | 2021-2024 | 2024-12-19 |
| Övervikt och obesitas | 2021-2024 | 2024-12-09 |
| Riskkonsumtion alkohol | 2021-2024 | 2024-12-09 |
| Sitter minst 10 timmar/dygn | 2021-2024 | 2024-12-09 |
| Svårt att lita på andra | 2021-2024 | 2024-12-09 |
| Utsatt för våld eller hot | 2021-2024 | 2024-12-09 |
| Riskabelt spelande | 2021-2024 | 2024-12-09 |
| Avstått tandläkarvård av ekonomiska skäl | 2021-2024 | 2024-12-09 |

## Vid ändring av nyckeltal

Ändra rätt konfiguration, kontrollera metadata, testa aktuell kommun och eventuell enhet samt uppdatera denna förteckning och berörda källtexter. Ett nytt ID ska inte införas enbart för att dess titel liknar ett gammalt mått. Provkör även jämförelser, simulatorer och nämnarberäkningar där måttet återanvänds.
