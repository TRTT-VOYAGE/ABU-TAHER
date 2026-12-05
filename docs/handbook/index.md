# Abu Taher — Founder profile and portfolio handbook

> **Repository:** TRTT-VOYAGE/ABU-TAHER  
> **Repository ID:** 529331693  
> **Visibility checked:** public (2026-12-05)

This is the curated handbook home for this repository. It documents the repository's role and verified operating guidance without claiming that untested integrations or production capabilities are live.

## Handbook

- [Architecture and boundaries](architecture.md)
- [Getting started](getting-started.md)
- [Operating guide](operations.md)
- [Security and privacy](security.md)
- [Troubleshooting](troubleshooting.md)
- [Evidence and change records](evidence.md)

## Existing repository documentation

- [Project directory](https://github.com/TRTT-VOYAGE/ABU-TAHER/blob/main/docs/PROJECT-DIRECTORY.md)
- [Repository portfolio](https://github.com/TRTT-VOYAGE/ABU-TAHER/blob/main/docs/REPOSITORY-PORTFOLIO.md)
- [Legacy Wiki Home](https://github.com/TRTT-VOYAGE/ABU-TAHER/blob/main/wiki/Home.md)
- [Verified portfolio](https://github.com/TRTT-VOYAGE/ABU-TAHER/blob/main/wiki/Verified-Portfolio.md)
- [Evidence standards](https://github.com/TRTT-VOYAGE/ABU-TAHER/blob/main/wiki/Evidence-Standards.md)


## Preserved legacy Wiki

The existing [Wiki source directory](https://github.com/TRTT-VOYAGE/ABU-TAHER/tree/main/wiki) remains intact. This handbook is the curated MkDocs build surface; legacy pages are not deleted or rewritten.

## Build and preview

From the repository root, install the pinned documentation tool and run:

~~~bash
python -m pip install mkdocs==1.6.1
mkdocs serve
mkdocs build --strict
~~~

The MkDocs site is built only from docs/handbook/. Existing root docs/ and wiki/ files remain preserved as source records.

## Change and evidence rules

Use feature branches and pull requests. Record exact commit SHAs, tests, workflow runs and GitHub read-back. Use PASS, FAIL, NOT TESTED, NOT VERIFIED and BLOCKED accurately.
