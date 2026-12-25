# ACRHO Challenge pour Claude

Plugin permettant de consulter depuis Claude le challenge de courses sur route de l'ACRHO : saisons, courses, classements, résultats, statistiques et suivi personnel. Projet non officiel ; le site officiel est [acrho.org](https://acrho.org).

## Installation

- **claude.ai** : page des plugins, « Add > Add marketplace », avec l'URL de ce dépôt. Connecte ensuite le serveur dans l'onglet « Connectors » du plugin.
- **Claude Code** : `/plugin marketplace add <propriétaire>/<dépôt>` puis `/plugin install acrho@acrho`.

## Clé API

Les outils personnels (`my_*`) demandent une clé API, envoyée dans l'en-tête `X-API-Key`. Dans Claude Code, définis la variable d'environnement `ACRHO_API_KEY`. Ne publie jamais ta clé.

## Données

Les requêtes du plugin sont envoyées à `https://acrho.run/mcp`, en lecture seule. Le plugin ne stocke rien lui-même. [Privacy](https://acrho.run/confidentialite.html#en)

## Licence

MIT
