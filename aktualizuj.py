"""Stahne zdroje a doplni nove domeny do coi.txt a dezinfo.txt.

Spusteni:  python aktualizuj.py

Stavajici pravidla zustavaji, nove domeny se pridaji, vse se seradi a zbavi duplicit.
Domeny uvedene ve vyjimky.txt se do seznamu nikdy nedostanou (a pripadne se odeberou).
Kdyz zdroj nejde stahnout nebo vrati podezrele malo domen, jeho seznam se nezmeni.
"""
import csv
import html
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

SLOZKA = Path(__file__).resolve().parent
DOMENA = re.compile(r"(?:[a-z0-9_](?:[a-z0-9_-]*[a-z0-9])?\.)+[a-z][a-z0-9-]*[a-z]")


def z_coi(text):
    # Jen nadpisy polozek: texty varovani zminuji i poctive weby (hudy.cz apod.).
    # CSV od COI se nepouziva, protoze zkracuje subdomeny (neco.webnode.cz -> webnode.cz).
    for blok in re.findall(r'class\s*=\s*"list_titles">(.*?)</p>', text, re.S):
        for nadpis in re.findall(r"<span>(.*?)</span>", blok, re.S):
            yield html.unescape(nadpis)


def z_konspiratori(text):
    for radek in csv.reader(text.splitlines()):
        if radek:
            yield radek[0]


def z_nelez(text):
    # "ac24.cz (1 047 000*)" -> ac24.cz
    for radek in csv.reader(text.splitlines()):
        if radek and radek[0].strip():
            yield radek[0].split()[0]


# seznam: [(adresa, funkce pro cteni, minimalni ocekavany pocet domen)]
SEZNAMY = {
    "coi.txt": [
        ("https://coi.gov.cz/pro-spotrebitele/rizikove-e-shopy/", z_coi, 1000),
    ],
    "dezinfo.txt": [
        ("https://konspiratori.sk/static/lists/zoznam.csv", z_konspiratori, 250),
        ("https://www.nelez.cz/csv.php", z_nelez, 30),
    ],
}


def na_domenu(text):
    """Z domeny nebo cele adresy udela holou domenu, nebo vrati None."""
    d = re.sub(r"^https?://", "", text.strip().lower())
    d = re.split(r"[/?#:]", d)[0].strip().removeprefix("www.")
    try:
        d = d.encode("idna").decode("ascii")  # hacky a carky -> xn--...
    except UnicodeError:
        return None
    return d if DOMENA.fullmatch(d) else None


def stahni(url):
    pozadavek = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (blocklist updater)"})
    with urllib.request.urlopen(pozadavek, timeout=60) as odpoved:
        return odpoved.read().decode("utf-8-sig", errors="replace")


def nacti_zdroj(url, cti, minimum):
    domeny = set()
    for polozka in cti(stahni(url)):
        d = na_domenu(polozka)
        if d:
            domeny.add(d)
        else:
            print(f"  přeskočeno (není doména): {polozka.strip()[:100]}")
    print(f"  {len(domeny):5} domén  {url}")
    if len(domeny) < minimum:
        raise ValueError(f"jen {len(domeny)} domén, čekal jsem aspoň {minimum}; změnil se formát?")
    return domeny


def nacti_vyjimky():
    soubor = SLOZKA / "vyjimky.txt"
    if not soubor.exists():
        return set()
    radky = (r.split("#")[0].strip() for r in soubor.read_text("utf-8-sig").splitlines())
    return {na_domenu(r) or sys.exit(f"vyjimky.txt: neplatná doména {r!r}") for r in radky if r}


def kryta(d, domeny):
    """||a.cz^ blokuje i x.a.cz, takze x.a.cz uz neni potreba pridavat."""
    casti = d.split(".")
    return any(".".join(casti[i:]) in domeny for i in range(1, len(casti) - 1))


def aktualizuj(nazev, zdroje, vyjimky):
    print(f"\n{nazev}")
    soubor = SLOZKA / nazev
    puvodni = soubor.read_bytes().decode("utf-8")
    radky = puvodni.splitlines()

    hlavicka, stare = [], set()
    for r in radky:
        if r.startswith("||"):
            d = na_domenu(r[2:].rstrip("^ "))
            if not d:
                raise ValueError(f"nerozumím pravidlu {r!r}")
            stare.add(d)
        elif r.startswith("!"):
            hlavicka.append(r)
        elif r.strip():
            raise ValueError(f"nerozumím řádku {r!r}")

    ze_zdroju = set()
    for zdroj in zdroje:
        ze_zdroju |= nacti_zdroj(*zdroj)

    zaklad = stare - vyjimky
    kandidati = ze_zdroju - vyjimky
    nove = {d for d in kandidati - zaklad if not kryta(d, zaklad | kandidati)}
    # Razeni bez pomlcek odpovida dosavadnimu razeni z Excelu, takze jsou zmeny v gitu citelne.
    vysledek = sorted(zaklad | nove, key=lambda d: (d.replace("-", ""), d))

    def sestav(hlavicka):
        return "\r\n".join([*hlavicka, "", *(f"||{d}^" for d in vysledek)]) + "\r\n"

    if sestav(hlavicka).splitlines() == radky:
        print("  beze změny")
        return
    dnes = f"! Last modified: {date.today().isoformat()}"
    hlavicka = [dnes if r.startswith("! Last modified:") else r for r in hlavicka]
    soubor.write_bytes(sestav(hlavicka).encode("utf-8"))
    print(f"  přidáno {len(nove)}, odebráno {len(stare & vyjimky)}, celkem {len(vysledek)}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    vyjimky = nacti_vyjimky()
    chyba = False
    for nazev, zdroje in SEZNAMY.items():
        try:
            aktualizuj(nazev, zdroje, vyjimky)
        except (OSError, ValueError) as e:
            print(f"  CHYBA, {nazev} zůstává beze změny: {e}")
            chyba = True
    sys.exit(chyba)


if __name__ == "__main__":
    main()
