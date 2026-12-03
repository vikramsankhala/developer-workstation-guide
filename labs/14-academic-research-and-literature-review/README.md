# Laboratory 14: Academic research and literature review

A review is a pipeline with a paper trail: question, search, deduplicate, screen, extract, synthesise.

**Time:** about 6 hours  
**Environment:** Labs\Literature\.venv

## The case

A doctoral scholar at the studio must show, in four weeks, what is known about AI tutoring for adult learners, and defend how papers were chosen.

## You will be able to

- Query open scholarly indexes by API
- Deduplicate and screen with recorded reasons
- Map citations
- Report a flow of included and excluded records

## Worked laboratory

File: [`dedupe_screen.py`](dedupe_screen.py)

Output from the Linux test run:

```text
found 5 unique 3
                                   title            decision
Adult numeracy with intelligent tutoring             include
   AI tutors for adult learners: a trial             include
              Chatbots in primary school exclude: not adults
```

Five records become three. Two adult studies are included and the primary-school study is excluded with its reason.

**Prompt for an AI coding assistant**

```text
Add fuzzy title matching to dedupe_screen.py and print every pair it merged with a similarity score for my approval. Merge nothing below the threshold I set.
```

**Verify:** Counts at each stage must add up: found equals duplicates plus screened.

## Costs

### Free

- Zotero, JabRef, pyalex, habanero, pandas, NetworkX, PyMuPDF, ASReview, scikit-learn, Biopython, VOSviewer, Bibliometrix, OpenRefine, Taguette, QualCoder, CATMA, Voyant, AntConc, Obsidian app, Logseq, GROBID, Docling, Crossref, Europe PMC, PubMed, arXiv, Unpaywall

### Free tier or free with conditions

- Rayyan Free (3 active reviews)
- CiteSpace Basic
- Mendeley with 2 GB cloud storage
- OpenAlex and Semantic Scholar APIs (keys and usage limits; check current terms)

### Paid options

- Rayyan Essential USD 4.99 and Advanced USD 8.33 per seat a month billed annually
- EPPI-Reviewer GBP 10 per user a month
- CiteSpace Advanced licences from USD 65
- Obsidian Sync, Publish and optional commercial licence
- Scopus and Web of Science subscriptions
- Zotero extra storage

## Software tutorials

### Free

#### zotero

*Lite · Scoop*

**Case.** Keep 300 PDFs, notes and tags under one roof.

Steps, not run:

1. Create collections for each screening stage.
2. Use the Duplicate Items view and merge with care.
3. Tag each excluded item with its reason.

**Check.** Item counts per collection match the flow diagram.

#### jabref

*Lite · Scoop*

**Case.** The thesis is in LaTeX and keys must stay stable.

Steps, not run:

1. Open the .bib file and set a citation key pattern.
2. Run the integrity check.
3. Fix missing DOIs by lookup.

**Check.** The thesis compiles with no undefined citations.

#### habanero

*Lite · Python wheel*

**Case.** Check that every DOI in the draft resolves to the claimed title.

Steps, not run:

1. Create Crossref(mailto=your_email).
2. For each DOI call works(ids=doi) and read the title.
3. List mismatches for manual review.

**Check.** No reference is accepted without a title match.

#### pandas

*Lite · Python wheel*

**Case.** Build the inclusion flow counts.

File: [`tools/case_pandas.py`](tools/case_pandas.py)

```python
import pandas as pd
d=pd.Series(["duplicate","excluded","included","excluded","included"])
print(d.value_counts().to_dict(), "total", len(d))
```

Output from the Linux test run:

```text
{'excluded': 2, 'included': 2, 'duplicate': 1} total 5
```

**Check.** Stage counts sum to the total.

#### networkx

*Lite · Python wheel*

**Case.** Find the paper everyone in the set builds on.

File: [`tools/case_networkx.py`](tools/case_networkx.py)

```python
import networkx as nx
g=nx.DiGraph([("B","A"),("C","A"),("D","A"),("D","B")])
pr=nx.pagerank(g); print(max(pr,key=pr.get), g.in_degree("A"))
```

Output from the Linux test run:

```text
A 3
```

**Check.** Paper A leads on both measures.

#### pymupdf

*Lite · Python wheel*

**Case.** Extract the abstract page of each PDF for screening.

File: [`tools/case_pymupdf.py`](tools/case_pymupdf.py)

```python
import pymupdf
d=pymupdf.open(); d.new_page().insert_text((72,72),"Abstract: adults learned faster."); d.save("a.pdf")
print(pymupdf.open("a.pdf")[0].get_text().strip())
```

Output from the Linux test run:

```text
Abstract: adults learned faster.
```

**Check.** Text matches the page; empty pages are queued for OCR.

#### asreview

*Full · Python wheel*

**Case.** 2,000 abstracts and one reviewer.

Steps, not run:

1. Import the deduplicated file into ASReview LAB.
2. Label a few clear includes and excludes as priors.
3. Screen until the pre-declared stopping rule is met.

**Check.** The stopping rule and number screened are reported.

#### scikit-learn

*Full · Python wheel*

**Case.** Rank unscreened abstracts by likely relevance.

File: [`tools/case_scikit-learn.py`](tools/case_scikit-learn.py)

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
tr=["adult tutoring trial","adult learners numeracy","crop disease images","bridge vibration"]
v=TfidfVectorizer().fit(tr)
m=LogisticRegression().fit(v.transform(tr),[1,1,0,0])
new=["tutoring adult workers","turbine vibration"]
print(m.predict_proba(v.transform(new))[:,1].round(2))
```

Output from the Linux test run:

```text
[0.59 0.42]
```

**Check.** The tutoring abstract ranks higher.

#### biopython

*Full · Python wheel*

**Case.** Search PubMed for health-literacy tutoring studies.

Steps, not run:

1. Set Entrez.email to your address.
2. Run Entrez.esearch(db="pubmed", term=query, retmax=50) and read the ids.
3. Fetch records and log the date.

**Check.** Count and query appear in the methods note.

#### VOSviewer

*Manual / server / web*

**Case.** Show keyword clusters in the field.

Steps, not run:

1. Export records with keywords in a supported format.
2. Create a co-occurrence map with a minimum count.
3. Merge synonyms with a thesaurus file.

**Check.** Cluster labels are justified by reading member papers.

#### Bibliometrix

*Manual / server / web*

**Case.** Chart publication growth and top sources.

Steps, not run:

1. Install the R package and start biblioshiny.
2. Import the database export.
3. Save the annual production and source plots.

**Check.** Totals equal the imported record count.

#### OpenRefine

*Manual / server / web*

**Case.** Journal names appear in nine spellings.

Steps, not run:

1. Import the export CSV and facet on journal.
2. Cluster similar values and review each merge.
3. Export the operation history as JSON.

**Check.** Reapplying the history to the raw file gives the same result.

#### Taguette

*Manual / server / web*

**Case.** Code interview transcripts about study habits.

Steps, not run:

1. Import transcripts with names replaced by codes.
2. Highlight and tag passages.
3. Export the codebook and tagged quotes.

**Check.** Every theme has quotes from more than one person.

#### QualCoder

*Manual / server / web*

**Case.** Mix audio and text coding in one project.

Steps, not run:

1. Create a project and import files.
2. Code, write memos and run a coding report.
3. Back up the project file.

**Check.** A second coder's sample agreement is reported.

#### CATMA

*Manual / server / web*

**Case.** A team annotates policy documents together online.

Steps, not run:

1. Create a shared project with a tagset.
2. Annotate one document independently.
3. Compare and revise tag definitions.

**Check.** Definitions include an example and a non-example.

**Cost and limits.** Web service; do not upload confidential text.

#### Voyant

*Manual / server / web*

**Case.** Get a first look at 50 abstracts' vocabulary.

Steps, not run:

1. Upload the texts or run Voyant Server locally.
2. Remove stopwords and inspect trends and contexts.
3. Open source passages for surprising terms.

**Check.** Each claim is backed by a passage you read.

#### AntConc

*Manual / server / web*

**Case.** How is the word engagement actually used?

Steps, not run:

1. Load plain-text files.
2. Run concordance and collocate searches.
3. Sample 50 lines and classify senses.

**Check.** Sense counts are reported with the sample size.

#### Logseq

*Manual / server / web*

**Case.** Daily research log with tasks.

Steps, not run:

1. Write journal entries and tag with [[papers]].
2. Query open tasks.
3. Export a weekly summary.

**Check.** Last week's decisions can be found in a minute.

#### GROBID

*Manual / server / web*

**Case.** Extract structured references from 100 PDFs.

Steps, not run:

1. Run the GROBID container locally.
2. Send one PDF to the full-text service.
3. Compare extracted references with the page.

**Check.** Error rate on a sample is recorded.

#### Docling

*Manual / server / web*

**Case.** Tables in reports must become data.

PowerShell, not run:

```powershell
docling report.pdf --to md
```

**Check.** Spot-checked cells match the PDF.

**Cost and limits.** Downloads models on first use.

#### Crossref

*Manual / server / web*

**Case.** Fill missing metadata for a reference.

PowerShell, not run:

```powershell
Invoke-RestMethod "https://api.crossref.org/works?rows=3&query.bibliographic=intelligent+tutoring+adults&mailto=you@example.org"
```

**Check.** The chosen record's authors and year match the PDF.

#### Europe PMC

*Manual / server / web*

**Case.** Get open-access full text for health studies.

PowerShell, not run:

```powershell
Invoke-RestMethod "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=health+literacy+tutoring&format=json&pageSize=5"
```

**Check.** hitCount and ids are logged.

#### PubMed

*Manual / server / web*

**Case.** Build a MeSH-based search string.

Steps, not run:

1. Use Advanced Search to combine MeSH and free text.
2. Save the string and result count.
3. Export in PubMed format.

**Check.** Re-running the string explains any count change by date.

#### arXiv

*Manual / server / web*

**Case.** Catch preprints not yet indexed elsewhere.

PowerShell, not run:

```powershell
Invoke-WebRequest "http://export.arxiv.org/api/query?search_query=all:intelligent+tutoring&max_results=5" -OutFile arxiv.xml
```

**Check.** Preprints are labelled as not peer reviewed.

#### Unpaywall

*Manual / server / web*

**Case.** Find a legal free copy for each DOI.

Steps, not run:

1. Call the REST API for a DOI with your email parameter.
2. Read best_oa_location.
3. Record DOIs with no open copy for library request.

**Check.** Every downloaded PDF has a recorded licence or source.

### Free tier

#### pyalex

*Lite · Python wheel*

**Case.** Pull recent works on adult tutoring with citation counts.

Steps, not run:

1. Set your contact email or API key as current OpenAlex terms require.
2. Call Works().search("intelligent tutoring adult learners").filter(from_publication_date="2020-01-01").get().
3. Save raw JSON with the query and date.

**Check.** The saved file lets you rebuild the table offline.

**Cost and limits.** The library is free; the service has usage limits.

#### CiteSpace

*Manual / server / web*

**Case.** Look for bursts: topics rising fast.

Steps, not run:

1. Prepare Web of Science style export.
2. Run a co-citation analysis with stated time slices.
3. Record parameter settings.

**Check.** Another person reproduces the burst list from the settings.

**Cost and limits.** A free Basic version exists; Advanced licences are paid.

#### Rayyan

*Manual / server / web*

**Case.** Two reviewers screen blind and resolve conflicts.

Steps, not run:

1. Upload the record set and invite the second reviewer.
2. Screen with blinding on, then unblind and resolve.
3. Export decisions with reasons.

**Check.** Agreement rate and conflicts resolved are recorded.

**Cost and limits.** Free plan has limits; PRISMA diagram and more reviewers are paid features.

#### Obsidian

*Manual / server / web*

**Case.** Turn reading notes into linked ideas.

Steps, not run:

1. Create one note per paper with a citekey title.
2. Link notes to concept pages.
3. Keep the vault in a backed-up folder.

**Check.** A concept page lists every paper that supports it.

**Cost and limits.** The app is free; Sync, Publish and a commercial licence are paid options.

#### Mendeley

*Manual / server / web*

**Case.** A supervisor's group already shares in Mendeley.

Steps, not run:

1. Install the reference manager and import a RIS file.
2. Join the shared collection.
3. Export back to BibTeX monthly.

**Check.** Library is recoverable outside the service.

**Cost and limits.** Free with 2 GB storage; larger storage comes through institutions.

#### OpenAlex

*Manual / server / web*

**Case.** Count works per year on the topic.

Steps, not run:

1. Send a works search with group_by=publication_year.
2. Include your key or email as the current policy requires.
3. Save the response.

**Check.** The yearly totals are archived with query and date.

**Cost and limits.** Open data; the API has usage limits and paid levels.

#### Semantic Scholar

*Manual / server / web*

**Case.** Find papers citing the key trial.

Steps, not run:

1. Use the Graph API citations endpoint for the paper id.
2. Add an API key if you need higher limits.
3. Back off on rate-limit responses.

**Check.** The citing list is saved with retrieval date.

### Paid

#### EPPI-Reviewer

*Manual / server / web*

**Case.** A funded review needs coding sheets and an audit trail.

Steps, not run:

1. Use the one-month trial to set up codes.
2. Import references and double-code a sample of 20.
3. Compare coding and fix the codebook.

**Check.** A costed decision is made before the trial ends.

**Cost and limits.** Paid per user; free for Cochrane and Campbell reviews.

## Pitfalls

- Search strings must be saved with date and database
- Automated screening needs a stated stopping rule
- An AI summary is not a reading

## Checkpoint

1. What makes a search reproducible?
2. Why record exclusion reasons?
3. Can a machine screen alone?

<details><summary>Answers</summary>

1. The exact string, database, date and filters.
2. So the selection can be checked and defended.
3. No; it prioritises, a person decides.

</details>
