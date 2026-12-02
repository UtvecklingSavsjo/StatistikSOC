# Överlämning av StatistikSOC till socialförvaltningen

**Dokumentdatum:** 2 december 2026

**Mottagare:** Socialförvaltningens verksamhetsansvariga och tekniska förvaltare

**Kontrollerad kodversion:** `e98d0f2`

**Status:** Publicerad dashboard med automatisk uppdatering av två typer av månadsstatistik. Kända kvalitetsbrister återstår.

## Börja här

StatistikSOC samlar offentlig statistik för att stödja socialförvaltningens uppföljning och jämförelser. Sidan visar bland annat LSS, äldreomsorg, ekonomiskt bistånd, hälsa, befolkning och ekonomi. Den innehåller även en simulator för kostnader och välfärdsteknik.

Den viktigaste informationen vid överlämningen är att **olika delar uppdateras på olika sätt**. En ny månad i Socialstyrelsens ekonomiska bistånd uppdaterar inte samtidigt arbetslösheten, årsstatistiken eller övriga sparade uttag. Källnamn och fliknamn räcker inte för att avgöra om en uppgift är aktuell.

- [Öppna dashboarden](https://utvecklingsavsjo.github.io/StatistikSOC/)
- [Öppna projektets GitHub-repo](https://github.com/UtvecklingSavsjo/StatistikSOC)
- [Se det automatiska jobbet och dess körningar](https://github.com/UtvecklingSavsjo/StatistikSOC/actions/workflows/socialstyrelsen-monthly.yml)

Använd webbplatsens länk för den aktuella versionen. En nedladdad HTML-fil är en kopia från nedladdningstillfället och får inte senare ändringar från GitHub. Den äldre adressen `dashboard_index.html` leder till den gemensamma dashboarden.

## Tre sätt att uppdatera uppgifterna

| Sätt | Vad det innebär | Exempel i projektet | Vad förvaltaren behöver göra |
|---|---|---|---|
| API vid sidladdning | Besökarens webbläsare hämtar uppgifter från en extern tjänst. | Koladas kommunnyckeltal och aktuella platsannonser. | Följa upp att tjänsten svarar och att måtten fortfarande är rätt. |
| Daglig automatisk import | Ett jobb på GitHubs servrar hämtar CSV-filer, kontrollerar dem och publicerar uppdateringen. | Hemtjänstens månadsserie för Sävsjö och Socialstyrelsens månadsstatistik för ekonomiskt bistånd. | Kontrollera körningar och agera vid fel. Ingen dator behöver vara påslagen. |
| Sparat uttag eller fast antagande | Värden ligger i sidans kod och ligger kvar tills någon ändrar dem. | Socialstyrelsens årsdata, folkhälsa, arbetslöshet, brott, migration, Försäkringskassefliken och simulatorns antaganden. | Utse ansvarig, kontrollera källan och beställa eller genomföra uppdatering. |

API-hämtning betyder senaste tillgängliga uppgifter hos källan, vilket kan vara ett tidigare statistikår. Sidan har ingen löpande bakgrundsuppdatering av API-data medan den står öppen. Ladda om sidan för ett nytt uttag; tidigare anrop återanvänds i sidans minne under besöket.

Den fullständiga förteckningen per flik finns i [Datakällor och API-kopplingar](datakallor-och-api.md). Exakta Kolada-koder finns i [Nyckeltalsförteckningen](kolada-nyckeltal.md).

## Vad automatiken för Socialstyrelsen omfattar

GitHub Actions kör Python-skriptet `scripts/update_socialstyrelsen.py` varje dag kl. **05.23 UTC**, motsvarande **06.23 svensk vintertid och 07.23 sommartid**. Körningen kan fördröjas hos GitHub. En extra körning kan startas med **Run workflow** på jobbets Actions-sida.

Hämtningen använder Socialstyrelsens offentliga **CSV-export via webbformuläret**, inte deras dokumenterade statistik-API. Ingen inloggning eller API-nyckel hos Socialstyrelsen behövs. Att exportfunktionen kan automatiseras innebär inte att dess formulärformat garanteras vara oföränderligt.

| Uppgifter | Urval | Senaste period i kontrollerad version |
|---|---|---|
| Månadsutveckling hemtjänst | Sävsjö, 65 år och äldre, båda könen, antal personer med hemtjänst i ordinärt boende, totalt. | September 2026. |
| Månadsstatistik ekonomiskt bistånd | Jönköpings län och länets 13 kommuner. Hushåll, utbetalt bistånd i tkr, barn, vuxna, mottagare inklusive barn, belopp per hushåll och per invånare. | Oktober 2026. |

Jobbet väljer de senaste två tillgängliga åren från källan. Det sparar äldre historik och kan ta in rättelser av tidigare månader. Saknade och sekretessmarkerade uppgifter sparas som saknade, inte som noll. Totalt antal biståndsmottagare beräknas som vuxna mottagare plus barn.

Godkända uppgifter sparas i `data/socialstyrelsen-monthly.json` och bäddas in i `index.html`. Därefter sparar jobbet ändringarna i Git och begär en ny publicering i GitHub Pages. Senaste kontrolldag sparas även när inga nya månader har tillkommit. Årsuppgifter, andra myndigheters uttag och simulatorns antaganden ingår inte i denna import.

Om hämtning eller validering misslyckas avbryts uppdateringen och de publicerade uppgifterna behålls. Om publiceringen misslyckas efter att filer har sparats kan GitHub-repot innehålla nyare data än webbplatsen. **Ett grönt hämtningsjobb är därför inte ensamt bevis för att publiceringen är klar.** Kontrollera även Pages-körningen och sidan.

## Att läsa dashboarden rätt

1. Kontrollera vald kommun och vilken kommun det enskilda diagrammet faktiskt avser. Äldreomsorgens trend-, tim- och månadsdiagram är fasta till Sävsjö även om huvudkommunen ändras.
2. Läs statistikperioden. Skilj på månadsuppgifter, årsuppgifter och uppgifter vid en viss mätdag. Summera inte månadsantal personer till ett årsantal unika personer.
3. Skilj på när källan publicerade statistiken och när dashboardens hämtning kontrollerades. Dagens kontrolldatum betyder inte att statistikperioden är dagens månad.
4. Skilj på saknad uppgift och noll. Sekretessmarkeringar ska inte ersättas med antagna värden.
5. Kontrollera enheten. Tusental kronor, kronor, personer, hushåll, andelar och procentenheter kan inte jämföras direkt.
6. Läs hur Höglandet och länet beräknas. Vissa andelar är ovägda medelvärden av kommuner. De är inte automatiskt samma sak som en befolkningsvägd regional andel.

Simulatorn visar beräkningar utifrån valda ingångsvärden och fasta antaganden. Den är inte en prognos från en myndighet eller ett fastställt ekonomiskt utfall. Vissa scenarier använder fortfarande Socialstyrelsens manuellt inlagda årsdata för 2025.

## Kända brister som följer med överlämningen

Följande är dokumenterade förvaltningsärenden, inte åtgärdade genom månadsautomatiken:

| Ärende | Konsekvens och rekommenderad hantering |
|---|---|
| Motstridiga årsuppgifter i SoS äldreomsorg | Hemtjänst 2025 för Sävsjö visas som 188 personer i kortet och 453 i årstrenden. Kontrollera uttag, definition och referenstidpunkt mot Socialstyrelsen innan jämförelsen används som beslutsunderlag. |
| Avvikande länsandel i samma flik | Hemtjänstens länsandel visas som 16,1 procent medan kommunernas redovisade andelar är 0,9–8,2 procent. Fastställ ett jämförbart underlag. |
| Sparade uttag åldras | Arbetslöshet, folkhälsa och flera andra delar omfattas inte av det dagliga jobbet. Planera deras uppdateringar separat. |
| Rubriker och faktisk datakälla skiljer sig | Brott och migration visar sparade Kolada-baserade uttag. Försäkringskassefliken använder närliggande Kolada-mått och äldre fältnamn; mått och enheter behöver granskas. |
| Saknade värden i summeringar | Vissa regionala beräkningar utelämnar saknade värden. LSS-boendets summering använder noll som bidrag för en saknad kommunuppgift. Kontrollera att underlaget är komplett innan totaler används. |
| Mobilvy och tillgänglighet | PDF-knappen kan hamna utanför skärmen i smal mobilvy. Fullständig tillgänglighetsgranskning och användartest återstår. |

Se även begränsningar och beräkningsregler i [Datakällor och API-kopplingar](datakallor-och-api.md). Dokumentationen intygar inte att alla statistikvärden har stämts av mot originalkällorna.

## Ansvar att utse vid överlämningen

Rollerna nedan är ett förslag till ansvarsfördelning. Namn, ersättare, kontaktvägar och servicenivå är inte beslutade i projektet.

| Roll | Ansvar | Namn och ersättare |
|---|---|---|
| Verksamhetsägare | Bestämmer användning, prioriteringar och om underlaget är lämpligt för verksamhetens beslut. | Att utse. |
| Dataansvarig | Godkänner definitioner, urval, perioder och manuella uppdateringar samt följer upp kända databrister. | Att utse. |
| Teknisk förvaltare | Felsöker API och import, testar ändringar, följer Actions och Pages samt återställer vid fel. | Att utse. |
| GitHub-behörighetsansvarig | Säkerställer kontinuitet, rätt behörigheter, kontotillgång och notifieringar. | Att utse. |

Koden ligger för närvarande hos GitHub-kontot **UtvecklingSavsjo**. Den tekniska dokumentationen innebär inte att ett verksamhetsansvar eller ett kontoägarskap redan har överförts. Kontinuiteten får inte vara beroende av en enda persons konto.

## Rekommenderad förvaltningsrutin

Den automatiska hämtningen finns redan. Följande mänskliga rutiner är förslag att besluta om vid överlämningen:

- Teknisk förvaltare följer notifieringar för misslyckade körningar och kontrollerar att Pages-publiceringen lyckas.
- Dataansvarig stämmer regelbundet av perioder och ett urval av värden mot källorna. En månatlig kontroll är en lämplig startpunkt.
- Dataansvarig går igenom de manuella datamängderna när nya källutgåvor publiceras och dokumenterar uttag, definitioner och datum.
- Verksamhetsägaren prioriterar de kända kvalitetsärendena och beslutar om lämplig användning tills de är lösta.

Praktiska steg för kontroller, uppdatering, felhantering och återställning finns i [Drift och förvaltning](drift-och-forvaltning.md).

## Checklista för mottagandet

- [ ] Verksamhetsägare, dataansvarig, teknisk förvaltare och ersättare är utsedda.
- [ ] Mottagarna kommer åt dashboarden, repot, Actions och relevanta inställningar.
- [ ] Notifieringar och kontaktväg vid fel är provade.
- [ ] En mottagare har följt en manuell Actions-körning och kontrollerat resultatet på webbplatsen.
- [ ] Kända databrister och prioriteringen av dem är genomgångna.
- [ ] Ansvar och rutin för varje manuell datamängd är överenskomna.
- [ ] Återställningsförfarandet och lagring av överlämningsunderlaget är genomgångna.

Dessa punkter dokumenterar vad som behöver bekräftas av mottagaren. De är inte markerade som genomförda genom att dokumentationen har skapats.
