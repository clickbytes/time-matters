# Source documents

The Polish texts in this directory are the sources of record of the research
that was done in conversation, outside the repository. They are kept as they
were written. Everything else in the repository is in English and cites them
by section.

| File | Contents |
|---|---|
| [HRCM_0_1-0_8_pelne_opracowanie.md](HRCM_0_1-0_8_pelne_opracowanie.md) | Polish original for versions 0.1–0.8. |
| [HRCM_0_1-0_8_full_record.md](HRCM_0_1-0_8_full_record.md) | English working reference for the same versions. |
| [HRCM_0_1-0_35_pelne_archiwum_prac.md](HRCM_0_1-0_35_pelne_archiwum_prac.md) | Extended Polish archive of versions 0.1–0.35, with reports, code and data. |
| [HRCM_0_22-0_25.md](HRCM_0_22-0_25.md) | Locator for a report that the archive cites under its own filename. |
| [HRCM_0_1-0_67_kompletny_kontekst_badawczy.md](HRCM_0_1-0_67_kompletny_kontekst_badawczy.md) | The hand-over document of 2026-12-01, Parts I–IV: the newest approach (the transfer of possibility and responsibility, with twenty questions), a chronology of versions 0.1–0.67, a register of models and reported numbers, and instructions for continuation and audit. |
| [HRCM_0_36-0_65_pelne_archiwum_prac.md](HRCM_0_36-0_65_pelne_archiwum_prac.md) | Continuation of the archive: the reports, scripts and selected data of versions 0.36–0.65. |

## Two lines of work

The research ran on two lines. The conversations produced archive versions
0.1 to 0.67 in steps of 0.01. The repository started from the archive of
0.1–0.8 as release 0.8.1, took up the quantum walk of archive 0.30–0.35 in
direction D1, and has its own releases. The conversations went on from 0.36
to 0.67 without the repository, and the repository went on from 0.9 to
0.10.23 without them.

**Archive versions above 0.8 are not releases of the repository.** Archive
0.36 is later work than archive 0.35 and has nothing to do with a release
number. In the [registry](../registry/archive.toml), `since` gives the
release in which a record entered, and `source` gives the archive version.

The two lines were brought together in release 0.10.24. The
[intake note](../reviews/0.10.24.md) says what was registered, what was
recomputed and where the two lines agree or pull apart.

## How the hand-over document is stored

The author handed over one document of 816,854 bytes and 12,603 lines,
*HRCM — kompletny kontekst badawczy do wykorzystania w innej pracy*. It is
stored without loss, cut at two places:

| Lines of the document | Stored as |
|---|---|
| 1–1065, Parts I–IV | `HRCM_0_1-0_67_kompletny_kontekst_badawczy.md` |
| 1066–1069, a separator line between blank lines | not stored |
| 1070–1097, the heading of the historical annex and of the archive, with four update notes | the start of `HRCM_0_36-0_65_pelne_archiwum_prac.md` |
| 1098–7636, the archive of versions 0.1–0.35 | not repeated: identical to lines 9–6547 of `HRCM_0_1-0_35_pelne_archiwum_prac.md` |
| 7637–12603, the closing line of that part and the addenda for 0.36–0.65 | the rest of `HRCM_0_36-0_65_pelne_archiwum_prac.md` |

At the place of the part that is not repeated, the continuation file carries
one line that begins with “Repository note”. It is the only text in the two
new files that the author did not write.

The copy of the 0.1–0.35 archive inside the document differs from the file
already in the repository in three places only: its title says 0.1–0.55, it
has the four update notes after its introduction, and its closing line is
worded differently. The repository file is unchanged.

[tests/test_sources.py](../tests/test_sources.py) puts the pieces together
again and compares the result with the SHA-256 of the document,
`d2165c0b29c78b0577a13fae28fe20896f7614080203ebc63299c18cbbb79317`.

## What the documents are and are not

The hand-over document says of itself that it is a synthesis of a
conversation and of preserved reports, and neither a transcript nor a
publication; that the programme is speculative; that the reported numbers
come from historical models and were not recomputed when it was written; and
that its versions 0.68–0.70 were planned and not carried out. Presence in
these files verifies nothing.

- Seventeen results of 0.36–0.67 have been recomputed in the repository, from
  their definitions and without the archive's scripts. The registry marks
  sixteen of them `reproduced` and one `checked`, and links the tests.
- The other results of 0.36–0.65 that the registry lists are marked
  `reported`.
- The results of archive 0.9–0.35 are in the registry only where a direction
  took them up, as D1 did with the walk of 0.30–0.35.
- The literature tables and bibliographies were copied by the source from
  earlier reports. Three references were checked while the material was
  taken in; they are named in the intake note.

The document quotes statements of the author from the conversations in their
original spelling.

## Not in the repository

The document lists fourteen ZIP packages with the original scripts, data and
plots of the archive versions, and an earlier summary,
`HRCM_streszczenie_calego_czatu_0_1-0_67.md`. They are not in the
repository. The archive files embed the scripts and selected data as text;
plots and full raw data are not included.
