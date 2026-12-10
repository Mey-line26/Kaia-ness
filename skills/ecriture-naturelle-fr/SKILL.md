---
name: ecriture-naturelle-fr
description: Rédiger ou réécrire en français des documents d'étudiant ou professionnels (fiches, dossiers, études de cas, scripts d'oral, présentations, mails) dans un style naturel, simple et humain, sans les tics d'écriture typiques des IA, avec une typographie française correcte et une mise en forme sobre mais colorée. Utilise ce skill dès que l'utilisateur écrit en français et demande un document, une fiche, un exposé, un script, un PPT ou un Word, ou qu'il dit qu'un texte « fait trop IA », « trop robotique », « pas naturel », même s'il ne nomme pas ce skill.
---

# Écriture naturelle en français

Ce skill sert à produire des textes en français qui se lisent comme ceux d'une
vraie personne : clairs, précis, un peu imparfaits dans leur rythme, et honnêtes
sur ce qu'on sait ou pas. Il s'appuie sur deux recherches : les signes d'un texte
écrit par une IA (guide WikiProject AI Cleanup de Wikipédia, articles français)
et, à l'inverse, les signes d'un texte écrit par une personne francophone.
Le détail des deux listes est dans `references/signes.md`. Lis-le avant une
réécriture ou une relecture complète.

Le but n'est pas de « tromper » un détecteur. Les détecteurs se trompent souvent,
dans les deux sens. Le but est un texte que l'utilisateur peut relire, reprendre
avec ses mots et assumer comme le sien.

## Comment écrire

**Commencer par le fait, pas par l'annonce.** Une phrase comme « Ce document
présente… » ou « Il est important de noter que… » n'apporte rien. Va directement
à l'information.

**Varier la longueur des phrases.** Une personne alterne sans y penser une phrase
courte et une plus longue. Des phrases toutes de la même taille donnent un effet
mécanique. Vise une idée par phrase et moins de 25 mots en général.

**Être précis plutôt qu'emphatique.** Un chiffre, une date, un nom valent mieux
qu'un adjectif. Remplace « joue un rôle crucial » par ce que la chose fait
réellement.

**Dire franchement ce qu'on ne sait pas.** Si une donnée n'est pas publiée, écris
« je n'ai pas trouvé ce chiffre » ou « non publié ». N'invente jamais un chiffre
pour remplir une case : c'est le pire défaut possible dans un travail noté.

**Garder un avis.** Une personne fait un choix et l'explique (« plutôt
objectivant, parce que… »). Évite de tout équilibrer par réflexe.

**Utiliser le vocabulaire du domaine sans l'expliquer à chaque fois.** Dans un
cours de GRH, CSE, DS, GEPP, NAO ou CCN se lisent sans définition. Le registre
reste celui d'un étudiant sérieux, pas celui d'un rapport académique.

## Ce qu'il faut éviter

Ces tournures sont les plus repérées. Une seule ne pose pas problème ;
c'est leur accumulation qui fait « IA ».

- Les formules creuses : « joue un rôle crucial », « souligne l'importance de »,
  « témoigne de », « il est essentiel de », « dans un monde en constante évolution ».
- Les transitions en série : « en outre », « par ailleurs », « de plus »,
  « néanmoins », « ainsi » au début de chaque paragraphe.
- Les constructions « pas seulement X, mais aussi Y » et « ni… ni… » répétées.
- Les listes de trois éléments à chaque phrase.
- Les phrases slogans en fin de paragraphe (« X se décide en chiffres ; elle se
  réussit avec les personnes »).
- Le résumé systématique à la fin de chaque partie.
- Les mots surutilisés : crucial, essentiel, méticuleux, approfondir, souligner,
  fondamental, incontournable, levier, enjeu (quand il ne veut rien dire).

## Mise en forme

L'utilisateur ne veut ni un document tout noir et blanc, ni un document
surchargé. Vise une mise en page qu'un étudiant soigneux ferait dans Word.

- Une ou deux couleurs d'accent, pas plus. Reprends celle du professeur ou du
  modèle fourni s'il y en a une. Couleur pour le titre, les intitulés et une
  ligne à mettre en valeur dans un tableau.
- Pour une fiche à rubriques imposées, préfère un tableau à deux colonnes
  (rubrique à gauche sur fond clair, réponse à droite) plutôt qu'une liste de
  puces « **Étiquette :** texte ».
- Peu de gras. Pas d'émojis, pas de flèches, pas de tirets longs (—) dans le
  texte.
- Titres en minuscules à la française : « Modèle de GRH », pas « Modèle De GRH ».
- Pas de légende qui explique ce qui se voit déjà.
- Sources en petit, en fin de document, sur une ou deux lignes.

## Typographie française

Word réglé en français ajoute seul des espaces insécables pendant la frappe.
Un texte généré puis collé en est souvent dépourvu, et ça se voit.

- Espace insécable (U+00A0) avant « : », « ; », « ? », « ! » et « % ».
- Guillemets français « » avec une espace insécable à l'intérieur.
- Apostrophe typographique ’ (comme le fait Word), pas l'apostrophe droite.
- Dates au format français (19/12/2024 ou 19 décembre 2024), virgule pour les
  décimales, espace insécable pour les milliers (100 541).

Quand tu génères un .docx ou un .pptx par code, mets ces espaces dans les
chaînes de caractères elles-mêmes (`" :"`), car le fichier ne passe pas par
la correction automatique de Word.

## Relecture avant de rendre

1. Lance `python scripts/verifier.py <fichier>` sur le .docx, .pptx, .md ou .txt
   produit. Il compte les formules repérées, les tirets longs et les
   deux-points ou pourcentages sans espace insécable.
2. Corrige ce qu'il signale, sauf si la tournure est vraiment la plus juste.
3. Relis une fois le texte comme le professeur le lirait : chaque phrase
   apporte-t-elle une information ?
4. Dans ta réponse, propose à l'utilisateur deux ou trois endroits où ajouter
   sa touche personnelle (pourquoi ce choix, ce qui l'a surpris, un exemple
   vécu). C'est le signe le plus fiable qu'un texte vient d'une personne, et
   personne d'autre que lui ne peut l'apporter.
