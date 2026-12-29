---
name: acrho-badges
description: Générer une planche PNG des badges ACRHO débloqués à partir d'une sortie my_achievements (rendu cross-platform : Python/Pillow, ou PowerShell sous Windows).
---

# Afficher une planche de badges

Quand l'utilisateur demande ses succès/badges (ex. « mes badges 2012 », « une planche ») :

1. Récupère la sortie `my_achievements` (avec le `seasonId` de l'année) : elle contient `items[]` avec `imageUrl`, `title`, `unlocked`, `condition`, `progress`/`target`.
2. Écris cette sortie dans un JSON (ex. `badges.json`).
3. Génère la planche PNG :
   - **Cross-platform** (Windows/macOS/Linux) : `python3 render-badges.py badges.json badges.png` (nécessite Python 3 + Pillow>=10 : `pip install Pillow`).
   - **Windows** (alternative) : `render-badges.ps1 badges.json badges.png` (PowerShell + System.Drawing).
4. Affiche/attache le PNG généré. Si une image est indisponible, le script continue et signale les titres manquants ; il ne prend que les `unlocked == true`.

Notes :
- Les images doivent être des URLs `https` sur `acrho.run` (sinon ignorées).
- Le rendu est une planche PNG locale ; si tu préfères, affiche les badges inline via `imageUrl` sans PNG.
