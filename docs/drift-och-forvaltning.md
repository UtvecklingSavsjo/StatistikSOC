# Drift och förvaltning av StatistikSOC

**Kontrollerad 2026-12-02.** Denna instruktion beskriver den befintliga lösningen och föreslår rutiner för mottagande förvaltning. Den utser inte personer eller beslutar en servicenivå.

## System och åtkomst

| Del | Plats och krav |
|---|---|
| Publicerad tjänst | [GitHub Pages](https://utvecklingsavsjo.github.io/StatistikSOC/). Ingen egen applikationsserver eller databas ingår. |
| Källkod och sparade månadsdata | [UtvecklingSavsjo/StatistikSOC](https://github.com/UtvecklingSavsjo/StatistikSOC). Publikt repo, huvudsaklig gren `main`. |
| Daglig import | [Actions-arbetsflödet](https://github.com/UtvecklingSavsjo/StatistikSOC/actions/workflows/socialstyrelsen-monthly.yml). |
| För ändringar i kod/data | Behörighet att skriva till repot och följa dess aktuella grenregler. |
| För konton och Pages-inställningar | Tillräcklig administrations-/förvaltningsbehörighet hos repoägaren. Skrivbehörighet innebär inte automatiskt tillgång till alla inställningar. |
| Hemligheter | Importen använder GitHubs tillfälliga jobbtoken. Inga externa API-nycklar finns konfigurerade i den aktuella lösningen. |

Repo och webbplats är offentliga. Lägg inte individuppgifter, interna ärenden, lösenord eller andra hemligheter i HTML, JSON, dokument eller Git-historik. Det automatiska jobbet förutsätter att GitHub Actions och Pages fortsätter vara aktiverade.

## Filkarta

| Fil | Funktion |
|---|---|
| `index.html` | Hela dashboardens gränssnitt, diagram, API-anrop, manuella data och genererade månadsdata. |
| `dashboard_index.html` | Omdirigering från den äldre adressen till `index.html`. |
| `scripts/update_socialstyrelsen.py` | Hämtning, parsning, kontroller, sammanfogning och generering av månadsuppgifter. |
| `data/socialstyrelsen-monthly.json` | Sparad historik och metadata för den automatiska importen. Ska versionshanteras ihop med den genererade HTML-filen. |
| `.github/workflows/socialstyrelsen-monthly.yml` | Schema, tester, import, commit/push och begäran om Pages-byggning. |
| `tests/test_socialstyrelsen.py` | Åtta tester för parser, perioder, maskering, historik, felhantering och HTML-generering. |
| `tests/fixtures/*.csv` | Offentliga, frysta exportexempel från 2026-12-02. |
| `docs/overlamning.md` | Översikt för mottagande verksamhet och checklista. |
| `docs/datakallor-och-api.md` | Datakällor, endpoints, urval och begränsningar. |
| `docs/kolada-nyckeltal.md` | Koder och visningsrubriker för konfigurerade Kolada-mått. |
| `docs/socialstyrelsen-automation.md` | Genomförandebeskrivning och protokoll från verifieringen av automatiken. |

## Kontrollera att månadsuppdateringen fungerar

1. Öppna Actions-arbetsflödet och välj senaste körningen. Kontrollera datum, status och vilka steg som körts. Ett grönt teststeg är inte samma sak som ett grönt importsteg.
2. Kontrollera steget **Hämta och validera månadsdata**. Loggen visar `checked_at`, `elder_latest`, `ekb_latest` och vilka filer som ändrats. En tom ändringslista är normal vid omkörning samma dag.
3. Kontrollera steget **Spara godkända uppgifter** och eventuell commit i `main`. Botens namn är `github-actions[bot]`. Senaste kontrolldag kan ge en commit även utan en ny statistikmånad.
4. Kontrollera **Publicera uppgifterna på GitHub Pages** och därefter den separata körningen **pages build and deployment**. Hämtningsjobbet väntar inte på att hela Pages-byggningen ska bli färdig.
5. Öppna dashboarden, ladda om den och kontrollera SoS-flikarnas senaste månad, källans datum och senaste kontrolldag. Stäm av några värden mot källan.

Ordinarie tid är 05.23 UTC varje dag. GitHub kan senarelägga körningar. I publika repo kan GitHub stänga av schemalagda jobb efter 60 dagar utan repoaktivitet. Lyckade dagliga importer ger normalt aktivitet genom kontrolldagens commit, men kontrollera att arbetsflödet fortfarande är aktivt vid långvariga fel eller uppehåll. [GitHubs beskrivning av schemalagda körningar](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

GitHub-notifieringar beror på mottagarens konto- och bevakningsinställningar. Det finns ingen särskilt konfigurerad larmmottagare eller separat jourtjänst i projektet. Bestäm mottagare och prova notifieringarna vid överlämningen.

## Starta en extra kontroll

1. Öppna [arbetsflödet i Actions](https://github.com/UtvecklingSavsjo/StatistikSOC/actions/workflows/socialstyrelsen-monthly.yml).
2. Välj **Run workflow** och grenen `main`.
3. Följ körningen och kontrollerna ovan. En startad eller köad körning betyder inte att den är klar.

Saknas knappen behöver mottagarens behörigheter och att arbetsflödet är aktiverat kontrolleras. Jobbet hämtar alltid `main`; använd inte denna manuella körning för att testa oprövad kod i en annan gren.

## Felsökning

| Symtom | Kontroll och åtgärd |
|---|---|
| Ingen ny månad men jobbet är grönt | Kontrollera om Socialstyrelsen verkligen publicerat en ny period och om vald kommun lämnat uppgifter. Kontrolldatum och statistikperiod är olika saker. |
| Importen är röd | Öppna första misslyckade steget. Vid nätverksfel kan en ny körning provas. Vid ändrade fält, rubriker eller värden behöver teknisk förvaltare granska källans export och parsern. |
| Tester är röda före import | Behandla det som ett kod-/testfel. Jobbet har då inte genomfört importen. Ändra inte källdata för att få testerna gröna. |
| Commit eller push nekas | Kontrollera `contents: write`, GitHubs inställningar och grenregler. Vid samtidig ändring i `main`, starta om jobbet från den nya versionen; använd inte force-push. |
| JSON och HTML skiljer sig | Kör `--check`. Gör ett nytt komplett uttag eller återställ ett sammanhängande tidigare par av JSON och HTML. |
| Jobbet är grönt men webbplatsen är gammal | Kontrollera separat Pages-byggning och senaste publicerade commit. Ladda sedan om webbläsaren. Kontrollera att länken går till StatistikSOC och inte originalrepot eller en nedladdad kopia. |
| Enstaka kort visar Ingen data | Kontrollera om källan saknar uppgift, enhet eller period för just KPI-koden. Det behöver inte innebära driftstopp. |
| Många Kolada-kort kan inte hämtas | Kontrollera nätåtkomst till `api.kolada.se`, API-svar, eventuella ändringar av KPI:er och tillåtna webbläsaranrop. Socialstyrelsejobbet reparerar inte Kolada-kopplingen. |
| Hela jobbfliken visar fel | Kontrollera både aktuella Platsbanken-anrop och Historical Ads-anrop. Ett delanrop som misslyckas kan slå ut hela jobbflikens hämtning. |
| Arbetslöshet eller andra sparade uttag är gamla | Dessa omfattas inte av automatiken. Använd rutinen för manuell uppdatering. |

Teknisk förvaltare bör dokumentera felorsak, berörd period, påverkade flikar och genomförd åtgärd i ett GitHub-ärende eller motsvarande förvaltningslogg. Bestäm i mottagandet vem som informerar användarna vid ett längre avbrott.

## Uppdatera manuella datamängder

Utse dataansvarig innan en löpande manuell rutin börjar gälla. Använd tabellen i [Datakällor och API-kopplingar](datakallor-och-api.md) för att hitta rätt datamängd; uppdatera inte en flik enbart utifrån dess namn.

1. Hämta originaluttag eller källfil. Spara källa, uttagsdatum, statistikperiod, kommuner, ålder/kön, måttdefinition, enhet och hantering av sekretess.
2. Stäm av jämförbarhet med föregående uttag. Ändringar av definition, geografiskt urval eller referenstidpunkt ska framgå för användaren.
3. Uppdatera rätt datakonstant i `index.html`, tillhörande källtext, statistikår, jämförelseår och eventuella tabellrubriker. Historiska importskript saknas för flera sådana uttag, så teknisk förvaltare behöver medverka.
4. För Socialstyrelsens årsdata måste även hårdkodade år i visningsfunktioner och simulatorer granskas. Att bara lägga in en ny årsnyckel gör inte automatiskt att diagrammen visar den.
5. Kör syntaxkontroll och månadskontrollen nedan. Kontrollera berörda flikar, kommunval, källnoter och beräkningar i webbläsaren.
6. Låt dataansvarig granska värden och definitioner. Spara ändringen i Git och publicera enligt ändringsrutinen. Kontrollera sidan efter publicering.

De automatiska månadsuppgifterna ska i normalfallet uppdateras med importskriptet, inte genom handredigering av dess genererade konstanter eller källnoter. Om en källrättelse behöver hanteras, kontrollera och hämta om originaluppgifterna.

För varje manuell uppdatering föreslås en uttagslogg med fälten **datamängd, originalkälla/länk eller fil, urval, enhet, referensperiod, uttagsdatum, ändring, granskare och Git-commit**. En sådan återkommande logg är ännu inte etablerad för alla sparade datamängder.

## Lokal utveckling och kontroll

Python 3.13 eller senare och Git behövs för importen. Python-paket behöver inte installeras. Node.js kan användas för JavaScript-syntaxkontrollen. Kommandona körs från projektmappen.

```sh
python -m unittest discover -s tests -v
python scripts/update_socialstyrelsen.py --check
python -m http.server 8765 --bind 127.0.0.1
```

Öppna därefter `http://127.0.0.1:8765/` för lokal kontroll. För ett verkligt uttag som uppdaterar lokal JSON och HTML:

```sh
python scripts/update_socialstyrelsen.py
python scripts/update_socialstyrelsen.py --check
```

Valfri JavaScript-syntaxkontroll, utan att köra dashboardens API-anrop:

```sh
node -e "const fs=require('node:fs');const vm=require('node:vm');const h=fs.readFileSync('index.html','utf8');for(const m of h.matchAll(/<script>([\s\S]*?)<\/script>/g))new vm.Script(m[1]);console.log('JavaScript syntax OK')"
```

De åtta testerna täcker de definierade importfallen. De är inte en fullständig testsvit för alla flikar, alla statistikdefinitioner, tillgänglighet eller alla framtida exportformat. De frysta fixturerna är testunderlag och ska inte användas som aktuell produktionsstatistik.

## Ändra kod och publicera

Arbeta i en ändringsgren när det är praktiskt möjligt, granska diffen och följ aktuella repo-/grenregler innan ändringen förs till `main`. Kör relevanta kontroller och verifiera på lokal sida. Bevara både JSON och genererad HTML i samma ändring när månadsdata ändras.

Push till `main` publiceras via GitHub Pages enligt inställningen `main` och katalog `/`. Ändring av importskript, tester eller arbetsflöde startar dessutom importjobbet. Importjobbets bot-committar följs av en uttrycklig Pages-byggbegäran. En framtida ändring av repoägare, reponamn, standardgren eller publiceringsmodell kräver kontroll av workflow, länkar, behörigheter och dokumentation.

Kända databrister ska inte döljas genom en teknisk publicering. Granska särskilt årsstatistiken och Försäkringskasseflikens mått innan de används i nya beslutsunderlag.

## Paus och återställning

Vid ett långvarigt fel kan behörig förvaltare inaktivera arbetsflödet i GitHub Actions. Webbplatsen ligger då kvar, men månadsdata uppdateras inte. Dokumentera pausen och aktivera jobbet igen efter rättning och verifiering.

Vid felaktig publicerad ändring, identifiera berörd commit och återställ med en ny korrigerande commit, exempelvis `git revert <commit-id>` efter granskning av vad den omfattar. Återställ JSON och HTML tillsammans för månadsdata. Skriv inte om delad Git-historik med force-push. Kontrollera därefter Pages och den publika sidan.

Git-historiken innehåller versioner av koden, dokumentationen och sparade månadsdata. Den är inte ett fullständigt historiskt arkiv över alla externa API-svar eller alla ursprungliga manuella uttag. Om en kommunal arkiv-/bevaranderutin krävs behöver mottagande verksamhet besluta hur den ska tillämpas.

## Underlag vid överlämningen

Vid kontrollen 2026-12-02 var workflow aktivt och senaste importkörning godkänd. Pages var byggt från `main`. Körningsunderlag: [46897109646](https://github.com/UtvecklingSavsjo/StatistikSOC/actions/runs/46897109646).

Verifierade exempel i publicerad dashboard: hemtjänst september 2026, 358 personer; ekonomiskt bistånd oktober 2026, 1 111 tkr, 116 hushåll och 185 mottagare för Sävsjö. Detta är en dokumenterad kontrollpunkt, inte ett löfte om vilka värden som ska visas efter nästa källuppdatering.
