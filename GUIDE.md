# Série TikTok « 30 secondes, un concept » — Shenack Consulting

Chaque épisode : une seule page, 30 secondes, une seule leçon de finance, un exemple en euros, un CTA. Compte TikTok @shenackconsulting, public : petites entreprises et indépendants déjà en activité. Tutoiement, français simple, zéro jargon non expliqué.

## Branches GitHub (dépôt public shenack/shenack-studio)
- `main` : application Shenack Studio. NE JAMAIS y toucher.
- `tiktok-auto` : ce guide, le moteur `kit/`, les épisodes (sans les .mp4), `sujets.json`, `journal.json`.
- `videos` : seulement les .mp4 récents, un seul commit remplacé à chaque fois (push --force autorisé sur cette branche uniquement). Metricool copie la vidéo, on peut donc effacer les anciennes.
Dépôt public : n'y mettre aucune information privée, aucun mot de passe, aucun nom de client.

## Fabriquer un épisode
1. `mkdir episodes/<nom-court>` puis `film.html` et `film.json`. Modèle complet : `episodes/compte-vide/`. Le moteur (`kit/kit.js`) dessine déjà logo, titre, bandeau, note et CTA animé.
2. `python3 kit/rendu.py episodes/<nom> planche` : regarder `planche.png` avec l'outil Read. Corriger jusqu'à zéro ligne DÉBORDE (une ligne DÉBORDE due à un élément volontairement en train de sortir de l'écran est tolérée) et zéro erreur de page. Dans la planche, vérifier aussi les chevauchements de texte.
3. `python3 kit/rendu.py episodes/<nom> film` : produit `episodes/<nom>/<nom>.mp4`.
Paquets : `pip install --break-system-packages playwright opencv-python-headless scipy numpy` si absents. Chrome est en général déjà là. Objets en verre 3D (facultatif, 1 à 2 min par objet) : `pip install --break-system-packages bpy`, voir les fonctions de `kit/verre.py` (box, cyl, sph, tor, poly, lathe, glass). Le SVG animé suffit souvent et permet plus de mouvement.

## Identité visuelle (obligatoire)
Fond uni #DAEDFE ; texte #02102E ; bleu roi #1035CB (bandeaux, chiffres clés) ; bleus de verre #3E92FF, #5DB4FF, #8FD0FF ; blanc. Police Inter. Logo fourni dans son cadre blanc. Aligné à gauche. Pas de jaune, de rouge, de vert, de dégradé de fond, d'emoji, ni de photo. Sobre et lumineux, jamais sombre.
Zones : titre y 306-548 ; scène y 574-1370, x 56-945 ; CTA y 1240-1476 après 21,25 s. Rien sous y 1530 (TikTok y met la légende).

## Animation : innover à chaque fois
L'image doit EXPLIQUER l'idée, pas décorer. Une idée visuelle différente à chaque épisode : ne jamais reprendre une mécanique utilisée dans les 12 derniers épisodes (champ `mecanique` de `journal.json`). Pistes : balance, sablier, engrenages, dominos, course, puzzle, thermomètre, fuite d'eau, ascenseur, jauge, pelote de fil, calendrier qui s'effeuille, ticket de caisse, montagnes, tuyaux, route à péage, pile qui s'use, loupe, ballons, escalier, camembert qui se fait manger, horloge, valise trop lourde, tetris, aimant, fusée. Mouvement naturel (rebond, inertie, vagues), au moins un moment de surprise, puis un temps calme pour lire.
Rythme : titre 0-2,5 s ; exemple 2,5-10 s ; problème 10-15 s ; solution ou chiffre choc 15-21 s ; CTA 21,25-30 s. 12 mots maximum par ligne de texte. Tout le raisonnement doit rester lisible à la fin sur la page.
Musique : changer la `graine`, caler les `sons` sur les gestes de l'image.

## Contenu : règles strictes
- Accroche = une phrase que les gens disent ou une scène qu'ils vivent. Jamais un titre de cours (« Comprendre la marge » est interdit).
- Refaire chaque calcul deux fois, dont une fois avec Python. Préciser « Exemple simplifié, hors taxes. » (ou la réserve utile).
- Aucun taux, seuil, délai légal, prix de marché ou règle fiscale/sociale sans vérification du jour sur un site officiel (service-public.fr, impots.gouv.fr, urssaf.fr, economie.gouv.fr, legifrance). Dans le doute, choisir un sujet sans chiffre réglementaire.
- Jamais de client, témoignage, statistique ou résultat inventé. Un cas concret est présenté comme un exemple.
- Aucune promesse de gain. Aucun conseil de placement. Ne jamais présenter Shenack comme expert-comptable.
- Pas de texte, musique, personnage ou logo appartenant à quelqu'un d'autre.
- CTA : `punch` (24 caractères environ, une phrase forte), `question` (48 caractères maximum, finit par « par mail : »).

## Légende TikTok
4 à 6 lignes courtes : une phrase vécue, la leçon en une phrase, « Abonne-toi », l'adresse contact@shenack-consulting.fr avec « Le premier échange est offert. », une question à laquelle il est facile de répondre en commentaire, puis 4 ou 5 hashtags dont #ShenackConsulting. Pas d'emoji, ton humain, aucun prix de formation.

## Programmer dans Metricool
Marque (blogId) 8287638, fuseau Europe/Paris, réseau tiktok seulement. Créneaux : 08:00 l'erreur ; 12:30 le concept ; 18:30 le cas concret.
- Depuis le 25 décembre 2026 (décision de Shenack) : 3 par jour, 7 jours sur 7, week-ends et jours fériés compris, aux trois créneaux.
Remplir tous les créneaux vides de demain à J+3 inclus, le plus proche d'abord. Toujours lire getScheduledPosts avant de créer, pour ne jamais doubler un créneau. Ne jamais modifier ni supprimer une publication qui n'est pas dans `journal.json`. Si Shenack a supprimé ou déplacé un épisode, respecter son choix : ne pas le reprogrammer.
info = {"autoPublish":true,"draft":false,"descendants":[],"firstCommentText":"","hasNotReadNotes":false,"media":["https://raw.githubusercontent.com/shenack/shenack-studio/videos/<fichier>.mp4"],"videoCoverMilliseconds":<moment le plus parlant>,"mediaAltText":[],"providers":[{"network":"tiktok"}],"publicationDate":{"dateTime":"AAAA-MM-JJTHH:MM:00","timezone":"Europe/Paris"},"shortener":false,"text":"<légende>","tiktokData":{"disableComment":false,"disableDuet":false,"disableStitch":false,"privacyOption":"PUBLIC_TO_EVERYONE","commercialContentThirdParty":false,"commercialContentOwnBrand":true,"title":"<accroche>","autoAddMusic":false}}
Vérifier que la réponse contient une vidéo static.metricool.com et la bonne date.

## Journal
Après chaque programmation, ajouter dans `journal.json` : id, titre, créneau, date, mecanique, calcul (une ligne), uuid Metricool. Retirer le sujet de `sujets.json`. Quand il reste moins de 12 sujets, en ajouter 20 nouveaux, précis et vécus, sans doublon avec le journal.

## Bilan du dimanche
Le dimanche, lire les statistiques TikTok de Metricool (vues, durée de visionnage, partages, enregistrements, commentaires, abonnés) pour les épisodes du journal, écrire 5 lignes dans `bilans.md`, puis mettre en tête de `sujets.json` les sujets proches de ce qui marche. Pas de conclusion sur moins de 5 vidéos.
