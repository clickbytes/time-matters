"""The Polish source documents in docs/ hold the hand-over document of 2026-12-01 without loss.

The document was cut into two new files, and the part that repeats the archive
of versions 0.1-0.35 was left out because the repository already holds it.
docs/README.md describes the cut. This test puts the pieces together again.
"""

import hashlib
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
HANDOVER_SHA256 = "d2165c0b29c78b0577a13fae28fe20896f7614080203ebc63299c18cbbb79317"
HANDOVER_BYTES = 816854
SEPARATOR = "\n\n---\n\n"
NOTE = re.compile(r"> \*\*\[Repository note\.\*\*[^\n]*\*\*\]\*\*\n\n")
BODY_START = "## Zakres archiwum"
OLD_END = "**Koniec zbiorczego archiwum HRCM 0.1–0.35.**"


def read(name):
    return (DOCS / name).read_bytes().decode("utf-8")


def test_handover_document_can_be_put_together_again():
    synthesis = read("HRCM_0_1-0_67_kompletny_kontekst_badawczy.md")
    continuation = read("HRCM_0_36-0_65_pelne_archiwum_prac.md")
    archive = read("HRCM_0_1-0_35_pelne_archiwum_prac.md")
    repeated = archive[archive.index(BODY_START): archive.index(OLD_END)]
    assert len(NOTE.findall(continuation)) == 1
    document = (synthesis + SEPARATOR + NOTE.sub(lambda _: repeated, continuation)).encode("utf-8")
    assert len(document) == HANDOVER_BYTES
    assert hashlib.sha256(document).hexdigest() == HANDOVER_SHA256


def test_new_source_files_carry_no_text_of_the_repository_but_the_note():
    continuation = read("HRCM_0_36-0_65_pelne_archiwum_prac.md")
    head, tail = NOTE.split(continuation)
    assert head.startswith("# ANEKS HISTORYCZNY") and head.rstrip().endswith("znajdują się w dodatku na końcu.")
    assert tail.startswith("**Koniec zachowanej części historycznej HRCM 0.1–0.35.**")
