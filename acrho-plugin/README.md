# ACRHO Challenge pour Claude

Plugin permettant de consulter depuis Claude le challenge de courses sur route de l'ACRHO : saisons, courses, classements, résultats, statistiques et suivi personnel. Projet non officiel ; le site officiel est [acrho.run](https://acrho.run).

## Installation

- **claude.ai** : page des plugins, « Add > Add marketplace », avec l'URL de ce dépôt. Connecte ensuite le serveur dans l'onglet « Connectors » du plugin.
- **Claude Code** : `/plugin marketplace add nDija/acrho-claude-plugin` puis `/plugin install acrho@acrho`.

## Outils personnels

Les outils publics fonctionnent sans authentification. Les outils `my_*` demandent un compte acrho.run lié et confirmé à un coureur, avec l'une de ces deux méthodes :

- **OAuth (recommandé)** : connecte le serveur depuis l'onglet « Connectors » du plugin sur claude.ai, ou depuis `/mcp` dans Claude Code.
- **Clé API (option pour Claude Code)** : définis la variable d'environnement `ACRHO_API_KEY`, envoyée dans l'en-tête `X-API-Key`. Ne publie jamais ta clé.

### Dépannage

Si tous les outils échouent avec une erreur 401, même les publics, la clé définie dans `ACRHO_API_KEY` est probablement invalide, expirée ou révoquée. Remplace-la ou supprime la variable.

## Obtenir une clé API
1. Connecte-toi à https://acrho.run puis ouvre **Paramètres de ton compte** → section **« Assistant MCP »**.
2. La clé n'est disponible que si le compte est lié et confirmé à un coureur ; sinon linke d'abord ton compte à un coureur (sinon les outils `my_*` restent désactivés).
3. Clique sur **« Générer une clé API »** (nom de clé facultatif). Si une clé active existe, confirme la rotation : l'ancienne est révoquée.
4. La clé est affichée **une seule fois** : copie-la immédiatement (« Copier ») et conserve-la, tu ne pourras plus la revoir.
5. Utilise-la comme variable d'environnement (`ACRHO_API_KEY`) ; ne la commite jamais.

Tu verras ensuite tes clés (nom, création, dernière utilisation, expiration) et pourras les **révoquer** dans la même section. Une seule clé active à la fois.

## Données

Les requêtes du plugin sont envoyées à `https://acrho.run/mcp`, en lecture seule. Le plugin ne stocke rien lui-même. [Privacy](https://acrho.run/confidentialite.html#en)

## Licence

MIT
