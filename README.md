# ManyBabies 6 Lab Manual

Lab manual for [ManyBabies 6](https://manybabies.org/MB6), served at <https://manybabies.org/mb6-manual/>. It is a [Quarto book](https://quarto.org/docs/books) modeled on [mb5-manual](https://github.com/manybabies/mb5-manual).

The site was built by Claude Opus 5.5 from the MB6 team's draft manual. The manual text is the team's own.

## Editing

1. Edit the `.qmd` file for the chapter. Chapter order is set in `_quarto.yml`; shared links are in `_variables.yml`.
2. Run `quarto render`, which rebuilds the site into `docs/`.
3. Commit the source and `docs/` together and push to `main`. GitHub Pages serves `docs/`.

## Registered report excerpts

Blue collapsible boxes quote the [Stage 1 Registered Report](https://osf.io/preprints/psyarxiv/fe7pj_v1). Each passage is one file in `registered-report/`, included wherever it is needed, so a passage used in several chapters is only edited once.

After editing a passage, check it against the PDF (needs Python 3 and `pdftotext` from poppler):

```
python3 scripts/check_quotes.py
```

If a new version of the report is posted, update `PDF_URL` in that script and rerun it to see which passages changed. Also update the page numbers in the box titles.

## License

[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Text and figures quoted from the registered report are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
