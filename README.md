# StatistikSOC

[Öppna dashboarden](https://utvecklingsavsjo.github.io/StatistikSOC/)

## Överlämning till socialförvaltningen

Börja med [överlämningsguiden](docs/overlamning.md). Den beskriver användning, ansvar att utse, uppdateringssätt och kända kvalitetsbrister.

[Ladda ner den översiktliga dokumentationen som Word](docs/StatistikSOC_oversikt_och_overlamning.docx).

- [Datakällor och API-kopplingar per flik](docs/datakallor-och-api.md) – direkt API, automatisk CSV-import och manuellt sparade uttag.
- [Drift och förvaltning](docs/drift-och-forvaltning.md) – kontroll av körningar, felhantering, manuell uppdatering och återställning.
- [Koladas nyckeltal och visningsrubriker](docs/kolada-nyckeltal.md) – teknisk förteckning över konfigurerade KPI-koder.

Överlämningsdokumentationen är kontrollerad 2026-12-02. Mottagande förvaltning behöver bekräfta ansvariga, åtkomst, notifieringar och hantering av kvarstående databrister.

## Automatisk månadsstatistik

Socialstyrelsens månadsuppgifter hämtas varje dag kl. 05:23 UTC (06:23 svensk vintertid, 07:23 sommartid). GitHub kan fördröja schemalagda körningar. Det går också att välja **Run workflow** under [Actions → Uppdatera Socialstyrelsens månadsstatistik](https://github.com/UtvecklingSavsjo/StatistikSOC/actions/workflows/socialstyrelsen-monthly.yml).

- Hemtjänst: Sävsjö, 65+, båda könen, antal personer, totalt.
- Ekonomiskt bistånd: länets 13 kommuner och Jönköpings län. Hushåll, utbetalt bistånd (tkr), barn, vuxna, mottagare inklusive barn, belopp per hushåll och belopp per invånare.
- Senaste två år väljs från källans formulär. Tidigare sparad historik behålls. Källans rättelser kan ändra äldre månader. Saknade och sekretessmarkerade uppgifter är inte nollor.
- Både statistikperiod, källans uppdateringsdatum och senaste lyckade kontrolldag visas på sidan. Årsuppgifter och andra datakällor omfattas inte av automatiken.

Jobbet använder Socialstyrelsens offentliga CSV-export. Inget konto, ingen ny hemlighet och inga externa Python-paket behövs. Alla uttag kontrolleras innan data och dashboard skrivs. Vid fel ligger de senaste godkända uppgifterna kvar. Fel visas i Actions och skickas via GitHubs vanliga notifieringar om dessa är aktiverade.

Godkända uppgifter sparas i `data/socialstyrelsen-monthly.json` och bäddas in i `index.html`. Därmed fungerar också en nedladdad HTML-fil. Daglig kontrolldag sparas i Git så att hämtningen går att följa. GitHub Pages publicerar från `main`; jobbet begär uttryckligen en ny byggning efter kontrollen, även efter bot-committar.

Den äldre adressen `dashboard_index.html` leder till samma uppdaterade dashboard, så att två versioner inte visar olika månadsserier.

## Lokal kontroll

Python 3.13 eller senare:

```sh
python -m unittest discover -s tests -v
python scripts/update_socialstyrelsen.py
python scripts/update_socialstyrelsen.py --check
python -m http.server 8765 --bind 127.0.0.1
```

CSV-fixturerna i `tests/fixtures` är offentliga uttag från Socialstyrelsens statistikdatabas, hämtade 2026-12-02. Ingen individdata ingår. Om Socialstyrelsen ändrar exportformatet ska importen stoppa; uppdatera och testa då parsern innan automatiken återupptas.
