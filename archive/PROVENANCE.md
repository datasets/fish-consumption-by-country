# Provenance

- Current series: https://bulks-faostat.fao.org/production/FoodBalanceSheets_E_All_Data_(Normalized).zip, FAOSTAT "Food Balances (2010-)", FAO update of 21 December 2026, downloaded 23 December 2026, sha256 6ffba564f0959fceb6218bb5b173cb010a6f84c8313a25270510fb64b480b16b
- Old series: https://bulks-faostat.fao.org/production/FoodBalanceSheetsHistoric_E_All_Data_(Normalized).zip, FAOSTAT "Food Balances (-2013, old methodology and population)", FAO update of 10 March 2023, downloaded 23 December 2026, sha256 b024e0be8a5a1bdb95ada78a43c5ba70655cfa0391a3ee04153c139ba43d42d7
- Both files are too big to keep here (60 and 70 MB). The build uses element 645, "Food supply quantity (kg/capita/yr)", for items 2960, 2761, 2762, 2763, 2764, 2765, 2766, 2767, 2769 (see `ITEMS` in `scripts/build.py`).
- Terms, https://www.fao.org/contact-us/terms/db-terms-of-use/en/, read 23 December 2026: datasets in FAO's statistical databases "are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)", with additional terms of use.
