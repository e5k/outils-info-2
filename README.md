# Outils informatiques appliqués aux géosciences II

Teaching materials for the third-year Bachelor course at the University of Geneva. The repository contains a Quarto book under the root project, presentations under `slides/`, and the associated data and resources.

[Shared template documentation](https://e5k.github.io/quarto-teaching-template/) · [Book structure reference](TEMPLATE.md) · [Template repository](https://github.com/e5k/quarto-teaching-template)

## Teaching blocks and classes

The course already separates **unnumbered teaching-block introductions** from **numbered class chapters** in root `_quarto.yml`:

| Entry | Introduction page | Class chapters |
|---|---|---|
| Course overview | `index.qmd`, used as a part landing page | None |
| Week 1 | `course/semaine_01_intro.qmd` | `course/semaine_01.qmd` |
| Week 2 | `course/semaine_02_intro.qmd` | `course/semaine_02.qmd` |
| Weeks 3–5 | `course/semaine_03-05_intro.qmd` | `course/semaine_03.qmd`, `course/semaine_04.qmd`, `course/semaine_05.qmd` |
| Weeks 6–8 | `course/semaine_06-08_intro.qmd` | `course/semaine_06.qmd`, `course/semaine_07.qmd`, `course/semaine_08.qmd` |

For example:

```yaml
- part: course/semaine_03-05_intro.qmd
  chapters:
    - course/semaine_03.qmd
    - course/semaine_04.qmd
    - course/semaine_05.qmd
```

The file used as `part:` supplies the teaching-block overview without consuming a chapter number. Its classes are ordinary numbered chapters, and the sequence continues across blocks. The “Semaines 3–5” wording in the introduction title is a teaching-schedule label, not a generated part number.

The home page also disables section numbering locally. References use the explicit unnumbered heading in `appendices/references.qmd`; other appendix chapters use letters independently of the main sequence.

The shared CSS hides chapter numbers in the left sidebar. Numbers remain in chapter titles, sections and cross-references. See [TEMPLATE.md](TEMPLATE.md) for examples, stable section identifiers and the distinction between display and actual numbering.

## Filenames and build scripts

Book order and page roles come from `_quarto.yml`, not from filename prefixes. The historical `semaine_XX` filenames remain appropriate for this course and are supported by the scripts.

Native Quarto can render a book with other explicitly listed QMD filenames. The current notebook builder has stricter discovery rules: it reads top-level `course/semaine_XX.qmd` or `course/class_XX.qmd` files, excluding 01. Introduction files are not notebook sources under that rule. It does not implement arbitrary chapter-to-slide mappings or nested notebook discovery.

Keep the course's own `_quarto.yml` files when importing shared template improvements. They contain the hierarchy, bibliography path, authors and other local values. No book configuration or runtime change was needed for the structure guide added on 6 November 2026.

## Build and preview

Activate the course's Python environment before executing analytical cells. From the repository root:

```sh
quarto preview
quarto render --profile answer
quarto render --profile question

python scripts/render_slides.py 4 --no-pdf
python scripts/render_notebooks.py 4
python scripts/render_all.py --no-pdf
```

The combined script builds slides, notebooks and the whole book, then asks whether to publish. A chapter's own `answers` or execution metadata can override the selected profile, so inspect the source and output when preparing a question-only version. Generated notebooks retain answer source; the conversion script does not filter their content using the book profiles.

The bibliography is the Zotero-managed `assets/OI2.bib`. Slide builds refresh the local copy under `slides/assets/` for standalone presentations.

## Shared template updates

The `template` remote points to `https://github.com/e5k/quarto-teaching-template.git`. Fetch and review an individual reusable commit before importing it:

```sh
git status --short
git fetch template
git show COMMIT
git cherry-pick -x COMMIT
```

Replace `COMMIT` with the reviewed hash. Keep lesson changes in separate commits and resolve local work before importing a feature. The course already contains the repeated-slide-title and author-icon controls introduced on 5 November 2026; do not import those same feature commits again.

For complete instructions, consult the [maintenance guide](https://e5k.github.io/quarto-teaching-template/maintenance.html#git-workflow). The local `TEMPLATE.md` is a portable documentation reference; it does not manage updates or alter the course hierarchy.
