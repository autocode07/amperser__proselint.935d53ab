"""Don't start a paragraph with 'But'.

---
layout:
source: Justin Jungé
source_url:
title:
date:       2016-03-10 12:31:19
categories: writing
---

Paragraphs should not start with certain bad words.

"""
from proselint.tools import existence_check, memoize


@memoize
def check(text):
    """Do not start a paragraph with a 'But'."""
    """TODO: Implement this function"""
    err = "but.start"
    msg = "Paragraphs should not start with 'But'."
    # Check for 'But', possibly preceded by whitespace and with common punctuation.
    # Regex start-of-line and end-of-word anchors ensure we're matching the start of a paragraph.
    list_of_bads = [r"^\s*But\b", r"^\s*But,"]
    return existence_check(text, list_of_bads, err, msg)
