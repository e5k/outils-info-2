# Outils informatiques appliqués aux géosciences II

**Sébastien Biass**, Université de Genève —
[ORCID 0000-0002-1919-9473](https://orcid.org/0000-0002-1919-9473)

[![Site du cours](https://img.shields.io/badge/site-e5k.github.io%2Foutils--info--2-2F4647)](https://e5k.github.io/outils-info-2/)
[![Licence : CC BY-NC-SA 4.0](https://img.shields.io/badge/Licence-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr)
[![Code : GPL v3 ou ultérieure](https://img.shields.io/badge/Code-GPL--3.0--or--later-blue.svg)](https://www.gnu.org/licenses/gpl-3.0.html)
[![Réalisé avec Quarto](https://img.shields.io/badge/R%C3%A9alis%C3%A9%20avec-Quarto-75AADB)](https://quarto.org)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24978361.svg)](https://doi.org/10.5281/zenodo.24978361)

Matériel du cours **Outils informatiques appliqués aux géosciences II**,
semestre d'automne de 3<sup>e</sup> année du Bachelor en sciences de la Terre du
[Département des sciences de la Terre](https://www.unige.ch/sciences/terre/) de
l'[Université de Genève](https://www.unige.ch). Le cours est donné en français.

Le cours renforce l'autonomie avec Python pour l'analyse de données
géoscientifiques : formuler une question de recherche à partir de données
réelles, en extraire l'information pertinente et y répondre de façon
reproductible, en développant les bases de la pensée statistique
(statistiques descriptives, inférence, corrélation et régression).

- **Site du cours :** <https://e5k.github.io/outils-info-2/>
- **Horaires :** [horaires des cours du Département des sciences de la Terre](https://www.unige.ch/sciences/terre/enseignement/horaires-des-cours)

## Contenu

| Semaines | Bloc | Données |
|---|---|---|
| 1 | Introduction, configuration de Python, VS Code et Jupyter | — |
| 2 | Données tabulaires avec `pandas` | Catalogue des volcans du Smithsonian GVP |
| 3–5 | Statistiques univariées : préparation, description, inférence | Glissements de terrain tsunamigènes (Dohmen et al., PANGAEA) |
| 6–8 | Statistiques bivariées : corrélation, régression, diagnostic | Propriétés de grès norvégiens (Qin & Han, Mendeley Data) |
| 9–11 | Projet personnel et présentations | Jeu de données choisi par l'étudiant·e |

| Dossier / fichier | Contenu |
|---|---|
| `index.qmd` | Page d'accueil : objectifs, programme, évaluation, ressources |
| `course/` | Chapitres hebdomadaires (`semaine_XX.qmd`), notebooks générés, images et données |
| `slides/` | Présentations revealjs (`slides_semaine_XX.qmd`) et exemple de présentation finale |
| `appendices/` | Documentation simplifiée (`pandas`, visualisation, NumPy/SciPy, `statsmodels`) et préparation des données |
| `scripts/` | Scripts de génération des slides, des notebooks et du livre |
| `assets/` | Styles, bibliographie (`OI2.bib`), aide-mémoires |
| `_extensions/` | Extensions Quarto |

Les examens et documents administratifs ne font pas partie de ce dépôt.

## Générer le site

Prérequis : [Quarto](https://quarto.org) ≥ 1.4 et un environnement Python avec
Jupyter, `pandas`, `matplotlib`, `seaborn`, `scipy` et `statsmodels`.

```bash
export QUARTO_PYTHON=/chemin/vers/python   # environnement Python avec Jupyter
quarto render --profile answer             # version enseignant (réponses visibles)
quarto render --profile question           # version étudiant (réponses masquées)

python scripts/render_slides.py 4 --no-pdf # slides d'une semaine
python scripts/render_notebooks.py 4       # notebook d'une semaine
python scripts/render_all.py --no-pdf      # slides, notebooks et livre
```

Le livre est généré dans `_book/`. La structure (parties, chapitres, annexes)
est définie dans `_quarto.yml` ; voir la
[documentation du modèle partagé](https://e5k.github.io/quarto-teaching-template/).
Les métadonnées `answers` d'un chapitre priment sur le profil choisi.

## Versions

Chaque année académique est archivée sous forme de tag git (p. ex. `2026` pour
l'automne 2026). Pour consulter ou regénérer une version précédente :

```bash
git checkout 2026
```

## Citer ce cours

> Biass, S. (2026). *Outils informatiques appliqués aux géosciences II* [Matériel de cours]. Université de Genève. Zenodo. <https://doi.org/10.5281/zenodo.24978361>

Ce DOI renvoie toujours à la version la plus récente. Chaque année a aussi son
propre DOI (automne 2026 : [10.5281/zenodo.24978362](https://doi.org/10.5281/zenodo.24978362)),
listé sur la [page Zenodo](https://doi.org/10.5281/zenodo.24978361).

## Réutilisation et licence

Ce cours est librement accessible dans l'espoir qu'il puisse être utile à d'autres.

- Le **matériel de cours** est publié sous licence
  [Creative Commons Attribution – Pas d'utilisation commerciale – Partage dans les mêmes conditions 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr)
  (texte complet : [`LICENSE`](LICENSE)).
  Cette licence ne couvre pas le contenu crédité : les figures tirées d'articles
  et de livres sont accompagnées de leurs références, et les jeux de données
  restent soumis aux licences de leurs auteurs (voir les annexes
  « Préparation des données »). Toutes les références et tous les crédits
  doivent être conservés.
- Sauf mention contraire, les **extraits de code et logiciels** sont publiés
  sous licence [GNU GPL v3 ou ultérieure](https://www.gnu.org/licenses/gpl-3.0.html)
  (`GPL-3.0-or-later`, texte complet : [`LICENSE-CODE`](LICENSE-CODE)).

<a href="https://fr.wikipedia.org/wiki/Ressources_%C3%A9ducatives_libres"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Global_Open_Educational_Resources_Logo.svg" alt="Ressources éducatives libres" width="120"></a>

Logo des ressources éducatives libres : Jonathas Mello,
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.fr).
