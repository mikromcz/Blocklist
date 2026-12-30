# Blocklist

Seznamy blokování pro AdGuard apd.

V AdGuard Home: Filters -> DNS Blocklists -> Add Blocklist.

## Aktualizace

``python aktualizuj.py`` stáhne zdroje, doplní nové domény do coi.txt a dezinfo.txt, seřadí je a odebere duplicity. Stačí Python 3, nic dalšího se neinstaluje.

Domény, které se nemají blokovat, patří do vyjimky.txt. Seznam filmyserialy.txt se udržuje ručně.

## CZ rizikové eshopy

Seznam rizikových obchodů podle České obchodní inspekce a dalších. Prakticky data ze seznamů níže spojená do jednoho.

Zdroje:
- https://www.coi.cz/pro-spotrebitele/rizikove-e-shopy/
- https://www.coi.cz/userdata/files/dokumenty-ke-stazeni/open-data/rizikove.csv
- https://kontrolawebu.pridat.eu/seznam-coi/
- https://addons.mozilla.org/cs/firefox/addon/kontrola-duveryhodnosti-webu/

Bloklist: ``https://raw.githubusercontent.com/mikromcz/Blocklist/main/coi.txt``

## CZ dezinfo

Seznam zpravodajských a publicistických webů, které jsou považovány za šiřitele dezinformací. Často se podílí na šíření agendy nazývané ruská propaganda či prokremelská dezinformační kampaň.

Zdroje:
- https://cs.wikipedia.org/wiki/Seznam_dezinforma%C4%8Dn%C3%ADch_web%C5%AF_v_%C4%8De%C5%A1tin%C4%9B
- https://www.nfnz.cz/domaci-konspiracni-servery/
- https://neovlivni.cz/vnitro-ma-databazi-dezinformacnich-webu-koho-na-ni-zaradilo/
- https://kontrolawebu.pridat.eu/seznam
- https://github.com/radeklat/blocklist-dezinformacni-weby
- http://www.atlaskonspiraci.cz/Doporu%C4%8Dovan%C3%A9_zahrani%C4%8Dn%C3%AD_zdroje_%C4%8Desk%C3%BDch_konspira%C4%8Dn%C3%ADch_web%C5%AF
- https://konspiratori.sk/static/lists/zoznam.csv
- https://nelez.cz/csv.php

Bloklist: ``https://raw.githubusercontent.com/mikromcz/Blocklist/main/dezinfo.txt``

## Filmy a seriály online

Online weby pro sledování filmů a seriálů, legální i nelegální. Vhodné např. pro veřejnou wifi, kde se streamování blokuje celé.

Zdroje:
- https://www.sitelike.org/similar/bombuj.tv/
- https://www.sitelike.org/similar/sosac.tv/
- https://www.siteprice.org/similar-websites/sledujfilmy.online

Bloklist: ``https://raw.githubusercontent.com/mikromcz/Blocklist/main/filmyserialy.txt``
