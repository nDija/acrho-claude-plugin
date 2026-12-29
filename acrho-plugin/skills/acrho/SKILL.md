---
name: acrho
description: Challenge de courses sur route de l'ACRHO (acrho.run). À utiliser pour les courses, le calendrier, les classements, les résultats, les catégories, les statistiques, ou « mes résultats », « mon classement », « mon VDOT ».
---

# ACRHO

Utilise les outils du serveur MCP ACRHO (lecture seule). Réponds dans la langue de l'utilisateur.

## Identifiants
- La plupart des outils prennent une année (`year`).
- `my_vdot` et `my_achievements` prennent un `seasonId`, pas une année : appelle d'abord `seasons` et reprends l'`id` de l'année voulue.
- `results` : appelle `races` pour l'année et passe un `routeId` pris dans `routes[]` (pas l'`id` de la course). Une course peut avoir plusieurs parcours : choisis un parcours avec `challenge: true` et `total` > 0. N'utilise pas `raceId` : il peut résoudre vers un parcours sans résultats.
- Pour les distances, utilise `routes[].distanceM`. N'utilise pas `totalDistanceM`, qui additionne les parcours d'une même course.
- `runner` prend un `runnerId`. Il n'existe pas de recherche par nom, et la réponse ne contient pas le nom du coureur ; si le coureur n'est pas classé, les champs sont `null` (pas d'erreur).

## Saison par défaut
L'année en cours peut être une saison ouverte sans résultats (début d'année, intersaison). Dans ce cas, propose la dernière saison clôturée et précise laquelle tu utilises.

## Limites
- `standings` donne le top 10 et le total ; `results` donne le top 20 et le total. Ne présente pas ces extraits comme complets.
- `provisional: true` signifie que le classement ou les points sont provisoires : signale-le.
- Une course `CANCELLED` n'a pas eu lieu : exclus-la des totaux.

## Données personnelles
Les outils `my_*` exigent une authentification : OAuth (à privilégier) ou clé API, avec un compte lié à un coureur. En cas d'échec, invite l'utilisateur à connecter le serveur ou à vérifier sa clé. Ne demande jamais à l'utilisateur de coller une clé dans la conversation.

`my_achievements` prend un `seasonId` (seulement les badges de cette saison). Chaque badge renvoyé contient : `imageUrl` + `thumbnailUrl` (l'image), `title`/`description`/`code`/`group` (le nom), et `condition` + `progress`/`target` + `unlocked` (+ `unlockedAt`/`earnedAtRaceId`) (la condition et la progression). Affiche l'image (via `imageUrl`, tel quel), le nom, la condition, gagné ou non, et la progression selon le `group` (voir ci-dessous). N'invente pas d'image. Beaucoup de badges : possibilité de préparer une planche unique en assemblant les images. Pour afficher une planche locale, suivez le skill `acrho-badges` du plugin.

### Progression des badges
`progress` et `target` sont des valeurs brutes, dont l'unité dépend du `group` :
- `PARTICIPATION` : courses (« 2/3 courses ») ; ne dépasse pas la cible à l'affichage.
- `DISTANCE` : mètres ; affiche en km (`19500/25000` → « 19,5/25 km »).
- `SPEED` : allure en millisecondes par km, plus bas = mieux ; affiche en min/km (`334438` → « 5:34 min/km, objectif 5:00 »).
- `CATEGORY` : `progress` semble être un classement (`217` = 217e), pas un compteur ; n'affiche pas « 217/3 ».
- `RACE`, `SEASON` : n'affiche que la condition et gagné ou non.
- `CLUB`, `BOOST` : compteurs (membres, Boosts).

## Présentation
Tableaux courts pour les classements, distances en km, dates au format français. Pour un bilan de saison : participations, rang, points, puis évolution.
