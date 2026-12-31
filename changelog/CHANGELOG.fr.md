# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- « Signaler un bug » inclut désormais une capture de l'écran de jeu dans le journal, pour voir et corriger plus facilement les problèmes d'affichage. L'image voyage uniquement avec le journal et n'est jamais enregistrée dans ta galerie.
- Faux rapports de plantage corrigés : quitter normalement, redémarrer ou ouvrir et fermer le lanceur ne compte plus comme un plantage. L'envoi automatique du journal ne se fait plus qu'après un vrai plantage.

## 1.0.8

- Nouveau Spawn aléatoire dans le panneau Système : les points de départ sont masqués et les positions mélangées au début du match. Les alliés restent proches, et en multijoueur le propriétaire du salon contrôle pendant que les invités suivent automatiquement.
- Les positions de départ en multijoueur restent maintenant synchronisées pour tous, y compris les joueurs qui rejoignent un salon manuellement. Points de spawn, couleurs des joueurs et équipes correspondent sur tous les appareils, avec un indicateur de synchro dans le lobby.
- Recherche de salon réparée : les salons sur Server SEA sont de nouveau trouvés de façon fiable, et les demandes d'ami affichent un badge rouge sur la bulle de chat jusqu'à acceptation ou refus.
- Signaler un bug peut maintenant envoyer ton log directement au développeur avec une courte note. L'envoi automatique après un crash est optionnel et désactivé par défaut, et le partage du fichier log enregistre toujours un zip avec le log actuel et le précédent dans Download.

## 1.0.7

- Nouvel éditeur d'Ajustement dans Outils : portée, dégâts, PV, vitesse et coût de 140 unités et bâtiments, jusqu'à 10x, avec valeurs d'origine et résultat, recherche, filtres de clan et profils nommés. Solo uniquement.
- Le multijoueur utilise toujours les stats par défaut. Entrer en multijoueur avec l'Ajustement actif redémarre une fois avec une explication claire ; votre profil redevient actif après fermeture et réouverture de l'app.
- Chargement plus rapide : chaque variante de stats a son propre cache, passer entre défaut, Balance et Ajustement ne reconstruit plus tout.
- Liste d'amis corrigée : le défilement ne remonte plus tout seul, et un ami ayant changé sa photo de profil n'apparaît plus en double.
- La sélection d'unité par double touche est plus sûre à forte population, et tous les écrans suivent maintenant l'orientation du lanceur.

## 1.0.6

- « Regarder IA contre IA » est terminé. Comment ça marche : activez « Regarder IA contre IA » dans le panneau Système avant l'escarmouche, choisissez une IA pour l'emplacement 1 comme pour les autres, puis lancez la partie. Le brouillard s'ouvre automatiquement et vous regardez simplement ; la caméra, la carte et les Stats restent utilisables. Les bonus Insane et Very Hard restent désactivés, pour une partie équitable.
- Nouvelle carte Stats IA : touchez l'icône Stats pour voir en direct le riz, l'eau, les unités et les bâtiments, plus les 14 statistiques de partie pour chaque IA. Les IA vaincues sont barrées, l'IA sélectionnée ressort, et le menu pause est dans la carte. La partie continue pendant qu'elle est ouverte.
- Les notifications couvrent maintenant toutes les IA, avec le nom de l'IA et la couleur de l'emplacement. La ligne standard sans nom est masquée.
- Carte spectateur carrée comme celle d'origine : déplacez-la, redimensionnez-la, masquez-la et touchez-la pour déplacer la caméra. Le HUD du bas reste masqué pendant que vous regardez ; le compteur FPS reste.
- Caméra Mixed réparée : pincez pour un zoom plat, glissez deux doigts vers le haut pour incliner en 3D, vers le bas pour revenir à la normale. Les modes caméra sont maintenant 3D, Normal et Mixed.
- Textes du panneau et du lanceur nettoyés dans les 13 langues. Server SEA affiche maintenant le nombre de joueurs connectés.

## 1.0.5

- Téléchargement depuis Steam corrigé : le bon manifeste de septembre est désormais vérifié en premier, et le message d'erreur indique honnêtement quand aucune version compatible n'a été trouvée sur Steam au lieu d'affirmer qu'un téléchargement a échoué.
- Correction du gel du lobby multijoueur pendant plusieurs secondes après l'entrée dans une salle ; les points de départ restent visibles pendant le chargement.
- Les libellés des menus et panneaux passent maintenant à la ligne au lieu d'être coupés, y compris les curseurs de triche.
- Nouvel interrupteur « Regarder IA contre IA » dans le panneau Système : en Escarmouche, l'emplacement 1 peut être confié à l'IA et vous ne faites que regarder. Les bonus de ressources Insane/Very Hard restent désactivés pendant le visionnage, pour un match équitable.

## 1.0.4

- Download from Steam (Experimental) : ajout de manifestes candidats de septembre–octobre pour que les propriétaires récupèrent la version compatible. Chaque candidat est vérifié par rapport à la taille et au hash exacts de l'exécutable avant le téléchargement complet.

## 1.0.3

- Starting Point Selection : touchez les points sur l'aperçu de la carte pour choisir les points d'apparition pour vous, vos alliés, l'IA et les emplacements multijoueur. Les couleurs suivent la couleur et l'équipe choisies, et Alliés à proximité place les alliés au point le plus proche.
- Faites défiler les listes de cartes, menus et listes déroulantes en glissant le texte — la barre de défilement et les flèches fonctionnent toujours.
- Interrupteur Balance dans Outils > Mod : touchez la ligne pour voir tous les changements d'unités, la pastille pour activer/désactiver (redémarrage requis).
- Les couleurs du lobby montrent les salons d'amis, rejoignables, presque pleins et pleins en un coup d'œil.
- Download from Steam (Experimental) vérifie maintenant les anciens manifestes pour la version compatible avant le téléchargement, et les erreurs Steam figurent dans le journal de rapport de bug.
- Gérer les mods ouvre directement le menu des mods, le carrousel du lanceur compte 15 captures, et le journal s'appelle logs/battlerealms.log.

## 1.0.2

- Téléchargement depuis Steam (Experimental) : connecte-toi avec ton propre compte Steam (QR ou mot de passe + Steam Guard) pour télécharger ta propre copie, avec progression, annulation/reprise et vérification de version. Ton mot de passe n'est jamais stocké ni envoyé à notre serveur ; l'option « se souvenir du compte » ne garde qu'un jeton chiffré sur ton appareil.
- Chat global et entre amis : touche un message pour le traduire dans la langue du lanceur, et règle la taille de police du chat (Petite / Normale / Grande).
- Profil : choisis ton Clan, il se synchronise avec ton avatar et la liste des joueurs en ligne ; changer de Clan ne remplace plus une photo de profil personnalisée.
- Les bulles de réponse tiennent maintenant dans le tiroir de chat et la fenêtre libre sans être coupées.
- Server SEA est activé par défaut sur une nouvelle installation ; si tu l'avais désactivé avant, il reste désactivé.
- La fenêtre de mise à jour affiche maintenant les nouveautés dans ta langue, avec un lien vers le changelog complet.

## 1.0.1

- Sélecteur de dossier corrigé sur Android 10 : les dossiers de stockage sont de nouveau visibles, et les sauvegardes/logs peuvent être écrits dans le dossier du jeu.

## 1.0.0

- Première version publique pour Android 7 et plus récent. Apporte ton propre dossier Battle Realms: Zen Edition — aucun fichier du jeu n'est inclus. Sélecteur de dossier manuel, plus détection dans le stockage interne et Download.
- Campagne, escarmouche et multijoueur, y compris les difficultés IA Very Hard et Insane.
- Jeu en ligne sur Server SEA, avec modes LAN et Server SEA + LAN, invitations d'amis dans ta salle et statut d'occupation des salles.
- Chat global et messages privés entre amis : texte, images, messages vocaux, emoji, réponses, mentions, réactions, signalement et blocage.
- Profils de joueurs : pseudo, avatar de clan ou photo personnalisée, bio, statut de présence, liste des joueurs en ligne et statut de match en direct avec temps écoulé.
- Contrôles tactiles et raccourcis personnalisables, curseur trackpad avec défilement exactement au bord de l'écran, course en un toucher et boutons HP/UI.
- Lanceur et panneau en jeu : réglages graphiques, échelle de rendu, palette de couleurs, compteur et graphe FPS, ping et indicateur de batterie.
- Choix du moteur de rendu (ANGLE sur Vulkan, Mesa Zink, GLES système Android) et téléchargements optionnels de pilotes GPU adaptés à ton appareil.
- 13 langues, intro sur la source officielle et lancement direct dans le jeu.
- Gestionnaire de mods pour importer mods et cartes, pause hors ligne depuis le panneau/chat et logs pour rapports de bugs.
- Cheats solo optionnels derrière un accord par session ; verrouillés en multijoueur.
