China has as much fish and seafood per person as Japan: about 42 kg in 2021. In 1970 China had 4 kg and Japan 61. This dataset gives the fish and seafood available per person in about 180 countries and territories, about 140 of them back to 1961, split into eight kinds.

## What stands out

- **Japan met China coming down.** It had 73 kg a person at its peak in 1988. China passed it in 2021.
- **The world has more than twice as much fish per person as in 1961.** It went from 9 kg to about 21 kg in 2021. Freshwater fish such as carp and tilapia did most of it, going from 1.5 kg to 8 kg.
- **Iceland had the most in 2021, at 91 kg.** Portugal had the most in the European Union, at 54 kg.
- **India has roughly three times what it had in 1970,** but that is still only 9 kg. (FAO changed its method in between.)

## Data

`data/fish-per-person.csv` has one row per country or region, year and series, in kilograms per person per year.

- `all_fish_kg`: all fish and seafood. The other columns ending in `_kg` split it by kind.
- `area_type`: `country`, or `group` for the world, regions and FAO's other groups.
- `series`: `2010 onwards` is FAO's current series. `1961 to 2013` is its older one. We keep both, and they overlap from 2010 to 2013.

"China" is mainland China. Hong Kong, Macao and Taiwan have their own rows, and there is a group row for all four.

## Caveats

- **The figures stop at 2021.** FAO's file has rows for 2022 to 2024, but they repeat each country's 2021 fish tonnage and change only the population. We left them out. [FAO's release calendar](https://www.fao.org/fishery/services/storage/fs/fishery/documents/fishstat/FishStatReleaseCalendar.pdf) plans figures up to 2023 for June 2027.
- **This is fish available, not fish eaten.** FAO takes what is caught and farmed, adds imports, subtracts exports, animal feed and other uses, and divides by population. It is the weight of the whole animal, with heads, bones and shells, so people eat well under these amounts.
- **Don't join the two series without checking.** For China, Japan and the world they agree closely. For about a third of countries they differ by more than a tenth in 2012.
- **Small places can mislead.** Visitors eat some of the fish in places such as Macao and the Maldives.
- FAO flags all of these per-person figures as estimates, and revises recent years.
- For what is caught and farmed, see [world fish production](https://datahub.io/core/fish-production). For meat, see [meat per person](https://datahub.io/core/meat-consumption-by-country).

## Source and licence

Food and Agriculture Organization of the United Nations (FAO), licensed under [Creative Commons Attribution 4.0](https://www.fao.org/contact-us/terms/db-terms-of-use/en/). FAO's page adds further terms, among them that the data may not be used to promote a commercial product. We shortened some country names. FAO does not endorse this dataset.

- FAO. 2026. FAOSTAT: Food Balances (2010-). Accessed on 23 December 2026. https://www.fao.org/faostat/en/#data/FBS. Licence: CC-BY-4.0.
- FAO. 2023. FAOSTAT: Food Balances (-2013, old methodology and population). Accessed on 23 December 2026. https://www.fao.org/faostat/en/#data/FBSH. Licence: CC-BY-4.0.

## Upkeep

Updated annually, when FAO adds new fish figures. A GitHub Actions job looks every quarter, runs `python3 scripts/build.py` and a data check, and commits if the figures changed. The figures above are from FAO's release of 21 December 2026.
