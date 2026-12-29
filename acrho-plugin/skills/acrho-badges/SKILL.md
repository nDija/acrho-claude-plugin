---
name: acrho-badges
description: Générer une planche PNG des badges ACRHO débloqués à partir d'une sortie my_achievements (rendu cross-platform avec Python/Pillow).
---

# Afficher une planche de badges

Quand l'utilisateur demande ses succès/badges (ex. « mes badges 2012 », « une planche ») :

1. Récupère la sortie `my_achievements` (avec le `seasonId` de l'année) : elle contient `items[]` avec `imageUrl`, `title`, `unlocked`, `condition`, `progress`/`target`.
2. Écris cette sortie dans un JSON (ex. `badges.json`).
3. Génère la planche PNG :
   - `python3 "<dossier de ce skill>/scripts/render-badges.py" badges.json badges.png` (Windows, macOS, Linux ; nécessite Python 3 et Pillow>=10 : `pip install Pillow`).
   - Le script est dans le sous-dossier `scripts/` du skill : utilise son chemin complet, et écris les fichiers `badges.*` dans le dossier de travail.
4. Affiche/attache le PNG généré. Si une image est indisponible, le script continue et signale les titres manquants ; il ne prend que les `unlocked == true`.

Notes :
- Les images doivent être des URLs `https` sur `acrho.run` (sinon ignorées).
- Les vignettes des badges, cachés compris, sont embarquées dans `assets/` : le script les lit en local et ne télécharge que celles des nouveaux badges. Ne liste ni ne montre les badges cachés tant qu’ils ne sont pas débloqués.
- Le rendu est une planche PNG locale ; si tu préfères, affiche les badges inline via `imageUrl` sans PNG.
