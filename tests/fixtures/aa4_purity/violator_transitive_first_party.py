from __future__ import annotations

# Transitive violation: no forbidden import here, but hayes_verify.provenance imports it.
from hayes_verify import provenance


def describe_provenance_builder():
    return provenance.build_provenance
