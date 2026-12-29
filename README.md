# Sahara Lab

**Which parts of the Sahara and its margins could support more vegetation, what would that cost, and where would intervention do harm?**

Explore 72 proposals, from protecting living roots on a farm to supplying water at continental scale. Compare the local evidence with engineering estimates, work through the water and energy bills, and choose an observation that could change the decision.

[Open the website](docs/index.html) · [Field guide PDF](docs/Sahara-Field-Guide.pdf) · [Research book PDF](docs/Sahara-Lab-Research.pdf) · [Editable chapters](research/)

Edition 04 contains **82 chapters** spanning 903 research pages, a 48-page field guide, 12 calculators and 72 proposed field studies. The research register has 1,043 records pointing to 1,006 distinct URLs. Several keys can refer to the same publication. The guide uses its own numbered bibliography.

## Choose a starting point

| I want to… | Open | Try this |
| --- | --- | --- |
| Get the argument quickly | [Field guide](docs/Sahara-Field-Guide.pdf) | Check how the same annual supply can give different woodland areas. |
| Find an idea | [Explorer](docs/explorer.html) | Search for fog, regrowth or desalination and try a calculator. |
| Compare alternatives | [36 questions](docs/ideas/index.html) | Follow both proposals and inspect their suggested studies. |
| Read in depth | [Research book](docs/research.html) | Start at chapter 79 for the conclusions, 77 for budgets or 78 for a field example. |
| Compare Israel and the Sahara | [Negev](research/17-negev.md), [reuse](research/18-reuse.md) and [Avdat](research/56-avdat.md) | Separate rainfall, redirected runoff and delivered water before comparing green areas. |
| Check a table | [Data guide](DATA.md) | Follow the source, units, assumptions and caveats through to a CSV. |
| Examine the evidence | [Guide source audit](docs/evidence.html) | Check which conclusion a reference actually supports. |
| Compare rainfall timing | [Station atlas](docs/atlas.html) | Compare Beer Sheva with Timbuktu, then consider storage and demand. |
| Test a water supply | [Monthly replay](docs/replay.html) and [reuse scenarios](docs/water.html) | Change the order of dry months or the share of flow already committed. |
| Plan local research | [Study ledger](docs/studies.html) and [field notebook](docs/field.html) | Replace illustrative prices, record competing explanations and define a stop condition. |

For a first read, try [the closing recommendations](research/79-choices.md). To try the field guide without a server, open `docs/Sahara-Explorer.html` in your browser after unzipping.

GitHub displays the source of HTML files. Use the published site or serve the included `docs` directory to try the interactive tools. The Markdown chapters and PDFs are directly readable from GitHub.

## Publish on GitHub Pages

Everything needed to serve the site is in **docs/**, including fonts, scripts, data, the two PDFs and `.nojekyll`. No server-side application, API keys or build service is needed for publication.

1. Review [rights and credits](RIGHTS.md), costs, data terms, authorship and publication scope. Choose the appropriate visibility for the source repository and the site.

2. Create an empty GitHub repository named `sahara-lab` under your account or organisation. If you received a ZIP, extract it. Use the folder that contains this README and `docs/` as the repository root. Keep the hidden file `docs/.nojekyll`.

3. For a fresh copy, run the following from that root, replacing `YOUR-ACCOUNT` with the owner. If you already cloned the destination repository, copy the contents into the clone and skip the initialisation and remote setup.

```sh
git init -b main
git add --all
git commit -m "Publish Sahara Lab research and field guide"
git remote add origin https://github.com/YOUR-ACCOUNT/sahara-lab.git
git push -u origin main
```

4. In the GitHub repository, open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, select **main** and **/docs**, then save. See [GitHub’s publishing source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

5. Once deployment finishes, use the site address GitHub displays, typically `https://YOUR-ACCOUNT.github.io/sahara-lab/`. Check the two PDF downloads, a proposal page and the field notebook from a phone as well as a desktop. Run the validation commands below locally. This branch has no automatic validation workflow.

Do not commit private field notes, household identifiers, precise locations of vulnerable sites, access credentials or unpublished agreements. GitHub Pages is a publication channel. Keep private material outside the repository.

## Preview locally

From the repository root run the following, then open [the local site](http://127.0.0.1:8000/).

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

## Edit, regenerate and test

Use Python 3.12, Node.js 22 and a fresh virtual environment. The checked-in site is already built. Run the complete build from the repository root when changing source content.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python tools/build.py
python tools/check.py
```

The checks cover arithmetic, preset and scenario comparisons, cross-page links and fragments, research citations, charts, downloadable tables and PDF text. They cannot verify that a cited study is generalisable, that a study price is available locally or that any site is safe to use. Browser testing is separate.

```sh
python -m playwright install chromium
python tests/browser.py
```

For the portable reading copies, run `python tools/portable.py ../release` after building. The full site has the richest cross-linking. To make a clean distribution from committed files, run `git archive --prefix=sahara-lab/ -o ../sahara-lab.zip HEAD`.

## How the repository fits together

| Directory | Contents |
| --- | --- |
| `research/` | Numbered Markdown research chapters, references keyed in square brackets, and the evidence behind the proposals |
| `data/` | Reference records, study assumptions, charts, comparisons and field questions |
| `guide/` | Short guide, its bibliography, Explorer presentation and calculator logic |
| `audit/` | Scope and limitations of guide citations |
| `templates/` | Shared HTML layouts and interactive page templates |
| `tools/` | Calculation, data processing, PDF typesetting and site builders |
| `docs/` | Public site, including hand-maintained browser assets and generated releases |
| `tests/` | Independent calculations and publication checks |

Edit the relevant source and regenerate before committing. Include updated public output in the same change. The publishing branch serves checked-in files. Never fix an error only in a generated PDF or HTML page.

## Interpretation

Sahara Lab is an AI-assisted research project prepared by ChatGPT with four Astra research contributors covering land restoration, oases and livelihoods, engineering, and climate. Chapters 80 and 81 and their sources were added later by Claude. Source notes distinguish observations, interpretations and illustrative trials. The studies and package costs are proposed exercises. They are not procurement offers, audited project outcomes, or engineering designs. Reporting an apparently suitable area is only the beginning of a site assessment.

Local rights, water claims, consent, ecosystem protection, health safeguards, operating capacity and the ability to stop are prerequisites for implementation. Intact desert can be the preferred outcome. No field visit, external peer review or stakeholder endorsement is implied.

See [how to contribute](CONTRIBUTING.md), [the change record](CHANGELOG.md) and [credits and reuse](RIGHTS.md).
