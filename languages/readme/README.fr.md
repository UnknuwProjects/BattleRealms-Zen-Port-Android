[![English](https://flagcdn.com/w20/gb.png) English](../README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md)

# Langues de Battle Realms

Tous les textes visibles du port Android, un fichier par langue : [`fr/strings.txt`](../fr/strings.txt) contient le launcher et le panneau, le texte du jeu et les sous-titres des dialogues. Si cette langue sonne faux dans le port, c'est ce fichier qu'il faut corriger. [`index.txt`](../index.txt) liste les langues et ce que chacune couvre.

**[Ouvrir le fichier de texte en français](../fr/strings.txt)**

Il n'y a aucune ressource du jeu ici. Ni audio, ni image, ni fichier original du jeu dans ce dossier — seulement du texte traduit. L'anglais est la langue par défaut et la source du texte du launcher et du panneau. Le texte original anglais du jeu et des sous-titres n'est pas publié ici ; il reste dans votre propre copie du jeu, le pack indonésien sert donc de référence pour la structure et les étiquettes de cette zone, à traduire face à votre copie.

## Couverture

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

Un ensemble complet compte 7 240 textes : 917 pour le launcher et le panneau, 4 206 pour le jeu et 2 117 lignes de sous-titres. « Dans ce pack » compte le texte traduit stocké ici. « Affiché en jeu » compte tout ce que le joueur voit : quand un pack n'a pas encore son propre texte de jeu ou de sous-titres, le port affiche le texte original des fichiers du jeu du joueur — le texte est là, ce n'est simplement pas une traduction stockée dans ce pack.

| Langue | Launcher et panneau | Texte du jeu | Sous-titres | Dans ce pack | Affiché en jeu |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](../README.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) | 917 | 4 206 | 2 117 | 7 240 | 7 240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 | 3 034 | 7 240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 | 3 034 | 7 240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 | 3 034 | 7 240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md) | 917 | 4 206 · depuis les fichiers du jeu | 2 117 · depuis les fichiers du jeu | 917 | 7 240 |

## Corriger une traduction

Pas besoin de coder — tout le travail consiste à éditer du texte dans un fichier.

1. Ouvrez [`fr/strings.txt`](../fr/strings.txt).
2. Cliquez sur l'icône crayon pour l'éditer ici même sur GitHub.
3. Trouvez la ligne et changez uniquement le texte après le signe `=` :

   ```ini
   send_log_now = Envoyer le log maintenant
   ```

   Le mot avant `=` (`send_log_now`) est une étiquette que le port recherche. Ne le changez jamais, et ne supprimez aucune ligne.
4. Certaines lignes contiennent des codes comme `%s` ou `%d`. Le port les remplace par un nom ou un nombre pendant le jeu, gardez-les donc tels quels et traduisez seulement les mots autour :

   ```ini
   cheat_s_on = Cheat : %s activé
   ```
5. Quand vous avez fini, descendez, écrivez une courte ligne sur votre changement, puis choisissez **Propose changes**, puis **Create pull request**. Votre modification nous arrive pour relecture ; une fois fusionnée, elle part dans la prochaine version et votre nom rejoint la liste des contributeurs ci-dessous.

C'est tout. Un vérificateur automatique tourne sur votre pull request et pointe la ligne exacte si une étiquette ou un code `%s` a changé par accident.

## Format du pack

Ce pack (`fr/strings.txt`) commence ainsi :

```ini
[language]
code = fr
name = French
ui = complete
game = fallback-stock
subtitle = fallback-stock

[ui]
send_log_now = Envoyer le log maintenant
[game]
!untranslated fallback=stock-game
[subtitle]
!untranslated fallback=stock-game
```

- `[ui]` — launcher, panneau et réglages. L’anglais est la source ; chaque langue porte les mêmes étiquettes dans le même ordre.
- `[game:<file>]` et `[subtitle:<folder>/<file>]` — texte du jeu et sous-titres des dialogues. L’étiquette porte l’entrée que le texte remplace (`e0001@1:0`) ; ne la changez jamais.
- Une langue sans son propre texte de jeu ou de sous-titres le dit clairement avec le marqueur `!untranslated`. Le port affiche alors le texte original des fichiers du jeu du joueur. Traduire cette zone, c’est remplacer le marqueur par les sections du pack indonésien, traduites face à votre copie, et la marquer `complete` dans `[language]` et `index.txt`.

Éditez uniquement le texte après ` = `. Gardez les marqueurs comme `%s`, `%d` et `%1$s` tels quels. Échappements : `\\` pour un antislash, `\n` pour un saut de ligne, `\t`, `\r`, et `\s` pour une espace au bord du texte. Les étiquettes courtes doivent rester courtes — un bouton deux fois plus long que l’anglais ne tient pas sur un écran de téléphone.

## Ajouter une langue

Copiez le dossier `en/` et renommez la copie avec le code de votre langue (par exemple `ja/` pour le japonais). Dans la copie, renseignez `code` et `name` dans la section `[language]` en haut, puis traduisez le texte après chaque `=` dans `[ui]`. Les marqueurs `[game]` et `[subtitle]` peuvent rester — le port affiche le texte des fichiers du jeu du joueur jusqu’à ce que quelqu’un traduise aussi cette zone. Ajoutez une ligne pour votre langue dans `index.txt`, puis ouvrez une pull request, une langue par demande. Une nouvelle langue du launcher a aussi besoin d’une entrée de menu, que nous ajoutons à la fusion de la traduction.

[`glossary.md`](../glossary.md) liste les termes qui doivent rester tels quels, et [`tools/validate.py`](../tools/validate.py) est le vérificateur que la CI lance sur chaque pull request.

## Contributeurs

Les traducteurs sont crédités ici et dans les notes de version.

- Texte du jeu et sous-titres en indonésien, tchèque, filipino et portugais, et texte du launcher en 13 langues : UnknuwProjects
