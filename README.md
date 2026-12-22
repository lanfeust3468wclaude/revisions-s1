# Révisions S1

- `index.html` : l'appli, servie par GitHub Pages. Ne pas la modifier à la main.
- `src/` : les sources. Après une modification, lancer `python3 src/build.py`.
- `src/integrer_echanges.py` : reporte dans les sources les échanges de séances faits dans l'appli. À lancer avant de modifier le planning, sinon ces échanges ne s'appliquent plus.
- Branche `progression`, fichier `progression.json` : les séances cochées et les révisions, écrites par l'appli.

La synchronisation demande un jeton GitHub à accès limité à ce dépôt (Contents : lecture et écriture). Il est saisi dans l'appli et reste dans le navigateur : ne jamais l'écrire dans le dépôt.
