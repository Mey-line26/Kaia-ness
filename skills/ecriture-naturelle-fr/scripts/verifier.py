#!/usr/bin/env python3
"""Relit un texte français et signale les tics d'écriture d'IA et les
problèmes de typographie. Accepte .docx, .pptx, .md et .txt.
Usage : python verifier.py <fichier>
Aucune dépendance en dehors de la bibliothèque standard."""
import re
import sys
import zipfile
from html import unescape

FORMULES = [
    "joue un rôle crucial", "joue un rôle clé", "joue un rôle essentiel",
    "souligne l'importance", "souligne l’importance", "témoigne de",
    "il est important de noter", "il est essentiel de", "il convient de noter",
    "en outre", "par ailleurs", "de surcroît", "force est de constater",
    "dans un monde en constante évolution", "pas seulement", "non seulement",
    "méticuleu", "approfondi", "crucial", "incontournable", "fondamental",
    "levier", "en somme", "en conclusion", "pour conclure",
]


def lire(chemin):
    if chemin.endswith((".docx", ".pptx")):
        with zipfile.ZipFile(chemin) as z:
            noms = [n for n in z.namelist()
                    if re.match(r"(word/document|ppt/slides/slide\d+)\.xml$", n)]
            morceaux = []
            for n in sorted(noms):
                xml = z.read(n).decode("utf-8")
                xml = re.sub(r"</w:p>|</a:p>", "\n", xml)
                morceaux.append(unescape(re.sub(r"<[^>]+>", "", xml)))
            return "\n".join(morceaux)
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    texte = lire(sys.argv[1])
    bas = texte.lower()
    problemes = 0

    trouvees = [(f, bas.count(f)) for f in FORMULES if bas.count(f)]
    print("Formules souvent repérées comme « IA » :" + ("" if trouvees else " aucune"))
    for f, n in trouvees:
        problemes += n
        print(f"  {n} × « {f} »")

    tirets = texte.count("—")
    if tirets:
        problemes += tirets
        print(f"Tirets longs (—) : {tirets}")

    sans_insecable = len(re.findall(r"(?<=\S) [:;?!%]", texte))
    if sans_insecable:
        problemes += sans_insecable
        print(f"Espace normale au lieu d'insécable avant : ; ? ! % : {sans_insecable}")

    guillemets = len(re.findall(r"« | »", texte))
    if guillemets:
        print(f"Guillemets « » avec espace normale (à remplacer par une insécable) : {guillemets}")

    phrases = [p for p in re.split(r"(?<=[.!?])\s+", texte) if len(p.split()) > 3]
    if phrases:
        longueurs = [len(p.split()) for p in phrases]
        moy = sum(longueurs) / len(longueurs)
        ecart = (sum((l - moy) ** 2 for l in longueurs) / len(longueurs)) ** 0.5
        print(f"Phrases : {len(phrases)}, {moy:.0f} mots en moyenne, écart type {ecart:.0f}")
        if ecart < 4:
            print("  Rythme très régulier : mélange davantage phrases courtes et longues.")
        longues = sum(1 for l in longueurs if l > 30)
        if longues:
            print(f"  {longues} phrase(s) de plus de 30 mots.")

    print("Rien à signaler." if problemes == 0 else f"Total à revoir : {problemes}")


if __name__ == "__main__":
    main()
