"""Redundant Acronym Syndrome (RAS) syndrome."""

from proselint.tools import memoize, preferred_forms_check


@memoize
"""Redundant Acronym Syndrome (RAS) syndrome."""

from proselint.tools import memoize, preferred_forms_check


@memoize
def check(text):
    """Suggest the preferred forms."""
    """TODO: Implement this function"""
    err = [
        r"\bATM machine\b",
        r"\bHIV virus\b",
        r"\bPIN number\b",
        r"\bIRA account\b",
        r"\bGUI interface\b",
        r"\bLCD display\b",
        r"\bISBN number\b",
    ]
    msg = [
        "ATM",
        "HIV",
        "PIN",
        "IRA",
        "GUI",
        "LCD",
        "ISBN",
    ]
    return preferred_forms_check(text, err, msg)
