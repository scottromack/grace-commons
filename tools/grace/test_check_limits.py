#!/usr/bin/env python3
"""Every value fits the limit of the place it is stored (Execution Contract Input 7; unit `contract: the standards
named once, and one limit rule`, Scott 2026-12-22): check.py's limit_findings reads an app's atoms, their key need and
offer lines and the caps their pages state, and finds an id the offering atom lets run longer than the needing atom
holds it. The planted failure: the needing atom's cap below the offering atom's."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check  # noqa: E402

BONDS = """# Bonds

Term key need fields: key, the value; pairs, the records.

Term key offer fields: key, the value; carried by, the records.
"""

DECLARATIONS = """# Shared vocabulary

Term declaration type: opaque | duration.

Term list id: opaque — a list's id.
"""

OFFERING = """---
title: List
---

# List

Term string cap: the bound on a list id's length and on a name's length in Unicode code points; 1,024 code points where a deployment declares none.

Term offer key: key list id; carried by lists.
"""

NEEDING = """---
title: Invitation
---

# Invitation

Term string cap: the bound on a string input's length in Unicode code points; {cap} code points where a deployment declares none.

Term need key: key list id; pairs invitations.
"""

APP = """---
title: Lists
---

# Lists

## Atoms

- **[List](../../atoms/list.idd)** — the lists.
- **[Invitation](../../atoms/invitation.idd)** — the invitations.
"""


class ValueFits(unittest.TestCase):
    def corpus(self, cap: str) -> Path:
        root = Path(tempfile.mkdtemp())
        (root / "library" / "atoms").mkdir(parents=True)
        (root / "library" / "apps" / "lists").mkdir(parents=True)
        (root / "library" / "bonds.md").write_text(BONDS, encoding="utf-8")
        (root / "library" / "shared-vocabulary.md").write_text(DECLARATIONS, encoding="utf-8")
        (root / "library" / "atoms" / "list.idd").write_text(OFFERING, encoding="utf-8")
        (root / "library" / "atoms" / "invitation.idd").write_text(NEEDING.format(cap=cap), encoding="utf-8")
        (root / "library" / "apps" / "lists" / "index.md").write_text(APP, encoding="utf-8")
        return root

    def test_fits(self):
        found = [f for f in check.limit_findings(self.corpus("1,024")) if f.code == "L-value-fits"]
        self.assertEqual(found, [])

    def test_planted_failure(self):
        # the planted failure: Invitation holds a list id to 512 code points, and List lets one run to 1,024
        found = [f for f in check.limit_findings(self.corpus("512")) if f.code == "L-value-fits"]
        self.assertEqual(len(found), 1)
        self.assertIn("List's list id may run to 1,024 code points", found[0].message)
        self.assertIn("holds it to 512", found[0].message)
        self.assertEqual(found[0].path.name, "invitation.idd")


if __name__ == "__main__":
    unittest.main()
