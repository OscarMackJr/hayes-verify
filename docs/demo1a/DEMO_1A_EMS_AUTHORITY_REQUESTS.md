# DEMO-1A EMS authority requests

A request is a written ask. Hayes sets no EMS value anywhere, and this register sets none: each row asks EMS governance for an authority that is absent at the pin. Transmitting a request is not Hayes's act; whether and how this register is sent is open for the developer.

- EMS commit (the confirmed pin): `62a8955dc28d9458cd1167fad314926e057c31fc`
- Hayes commit (conditions 4, 5 and 7-10): `23094e6877a3a12e81c5facfd2c1212563a38d11`
- Condition map `document_sha256`: `647c85385a31fcb8af25b0461085aad9979d82ad53aa82d91f794cdfc376c91a`
- Candidate record `condition_map_sha256`: `647c85385a31fcb8af25b0461085aad9979d82ad53aa82d91f794cdfc376c91a`
- Rows: 176 under 5 request ids

## EMSREQ-APPLIC-RULES

- Gap: The EMS applicability authority carries no applicability rule for the control, so the Phase 22 resolver leaves its applicability unresolved.
- Missing authority: An EMS-published not-applicable rule and its authority for the control, in a shape the Phase 22 resolver recognises.
- Evidence:
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/archive_assessment_applicability_authority.json:26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`
- EMS facts at the pin:
  - `archive_unresolved_reason_counts`: `{"CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED": 80}`
  - `archive_classification_prerequisites`: `[["production", "internet_exposed", "contains_customer_data", "ai_enabled", "owner", "tier", "service_criticality", "data_classification"]]`
- Rows: 80

### Hayes-side contract fact (not an EMS ask)

Resolving applicability would also need the 8 classification inputs the EMS archive authority names (production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality, data_classification), and the C1-approved target contract cannot carry them (additionalProperties: false). That second half is a Hayes-side contract fact, not an EMS ask; it is recorded here and not re-opened (D22-07, D23-20).

| control | condition | candidate of |
|---|---|---|
| EMS-CTRL-001 | 2 | none |
| EMS-CTRL-002 | 2 | none |
| EMS-CTRL-003 | 2 | none |
| EMS-CTRL-004 | 2 | none |
| EMS-CTRL-005 | 2 | none |
| EMS-CTRL-006 | 2 | none |
| EMS-CTRL-007 | 2 | R3 |
| EMS-CTRL-008 | 2 | none |
| EMS-CTRL-009 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-010 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-011 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-012 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-013 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-014 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-015 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-016 | 2 | none |
| EMS-CTRL-017 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-018 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-019 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-020 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-021 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-022 | 2 | R1, R2, R3 |
| EMS-CTRL-023 | 2 | R3 |
| EMS-CTRL-024 | 2 | R3 |
| EMS-CTRL-025 | 2 | R3 |
| EMS-CTRL-026 | 2 | R3 |
| EMS-CTRL-027 | 2 | R3 |
| EMS-CTRL-028 | 2 | R3 |
| EMS-CTRL-029 | 2 | R3 |
| EMS-CTRL-030 | 2 | R1, R3 |
| EMS-CTRL-031 | 2 | R3 |
| EMS-CTRL-032 | 2 | R3 |
| EMS-CTRL-033 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-034 | 2 | R3 |
| EMS-CTRL-035 | 2 | R3 |
| EMS-CTRL-036 | 2 | R3 |
| EMS-CTRL-037 | 2 | R3 |
| EMS-CTRL-038 | 2 | R3 |
| EMS-CTRL-039 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-040 | 2 | R3 |
| EMS-CTRL-041 | 2 | R3 |
| EMS-CTRL-042 | 2 | R1, R2, R3 |
| EMS-CTRL-043 | 2 | R3 |
| EMS-CTRL-044 | 2 | R3 |
| EMS-CTRL-045 | 2 | R3 |
| EMS-CTRL-046 | 2 | R3 |
| EMS-CTRL-047 | 2 | R3 |
| EMS-CTRL-048 | 2 | R3 |
| EMS-CTRL-049 | 2 | R3 |
| EMS-CTRL-050 | 2 | R3 |
| EMS-CTRL-051 | 2 | R3 |
| EMS-CTRL-052 | 2 | R1, R3 |
| EMS-CTRL-053 | 2 | R3 |
| EMS-CTRL-054 | 2 | R3 |
| EMS-CTRL-055 | 2 | none |
| EMS-CTRL-056 | 2 | none |
| EMS-CTRL-057 | 2 | none |
| EMS-CTRL-058 | 2 | none |
| EMS-CTRL-059 | 2 | none |
| EMS-CTRL-060 | 2 | none |
| EMS-CTRL-061 | 2 | R3 |
| EMS-CTRL-062 | 2 | R1, R3 |
| EMS-CTRL-063 | 2 | R3 |
| EMS-CTRL-064 | 2 | R3 |
| EMS-CTRL-065 | 2 | R3 |
| EMS-CTRL-066 | 2 | R3 |
| EMS-CTRL-067 | 2 | R3 |
| EMS-CTRL-068 | 2 | R3 |
| EMS-CTRL-069 | 2 | R3 |
| EMS-CTRL-070 | 2 | R3 |
| EMS-CTRL-071 | 2 | R3 |
| EMS-CTRL-072 | 2 | R3 |
| EMS-CTRL-073 | 2 | R3 |
| EMS-CTRL-074 | 2 | R3 |
| EMS-CTRL-075 | 2 | R1, R3 |
| EMS-CTRL-076 | 2 | R3 |
| EMS-CTRL-077 | 2 | R3 |
| EMS-CTRL-078 | 2 | R3 |
| EMS-CTRL-079 | 2 | R1, R2, R2P, R3 |
| EMS-CTRL-080 | 2 | R3 |

## EMSREQ-SCOPE-EVIDENCE

- Gap: The catalog and the scope registry disagree on the control's scope and evidence authority.
- Missing authority: One EMS-authoritative scope and evidence authority for the control, agreed between the catalog and the scope registry.
- Evidence:
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/control_catalog.yaml:03c9faa44af37860fe268a74bcb4468e8bfd34c4`
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/control_scope_registry.yaml:9e896688c58eedd9930f1f5a11acc48d14458934`
- Rows: 14

| control | condition | candidate of |
|---|---|---|
| EMS-CTRL-001 | 3 | none |
| EMS-CTRL-002 | 3 | none |
| EMS-CTRL-003 | 3 | none |
| EMS-CTRL-004 | 3 | none |
| EMS-CTRL-005 | 3 | none |
| EMS-CTRL-006 | 3 | none |
| EMS-CTRL-008 | 3 | none |
| EMS-CTRL-016 | 3 | none |
| EMS-CTRL-055 | 3 | none |
| EMS-CTRL-056 | 3 | none |
| EMS-CTRL-057 | 3 | none |
| EMS-CTRL-058 | 3 | none |
| EMS-CTRL-059 | 3 | none |
| EMS-CTRL-060 | 3 | none |

## EMSREQ-CONTROL-VERSION

- Gap: EMS publishes no per-control version; the profile schema requires a semantic version for every profiled control.
- Missing authority: An EMS-published per-control semantic version (MAJOR.MINOR.PATCH).
- Evidence:
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/control_catalog.yaml:03c9faa44af37860fe268a74bcb4468e8bfd34c4`
- EMS facts at the pin:
  - `catalog_version`: `"2A-1.0"`
  - `catalog_per_control_version_keys`: `0`
- Rows: 80

| control | condition | candidate of |
|---|---|---|
| EMS-CTRL-001 | profile field control_version | none |
| EMS-CTRL-002 | profile field control_version | none |
| EMS-CTRL-003 | profile field control_version | none |
| EMS-CTRL-004 | profile field control_version | none |
| EMS-CTRL-005 | profile field control_version | none |
| EMS-CTRL-006 | profile field control_version | none |
| EMS-CTRL-007 | profile field control_version | R3 |
| EMS-CTRL-008 | profile field control_version | none |
| EMS-CTRL-009 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-010 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-011 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-012 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-013 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-014 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-015 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-016 | profile field control_version | none |
| EMS-CTRL-017 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-018 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-019 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-020 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-021 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-022 | profile field control_version | R1, R2, R3 |
| EMS-CTRL-023 | profile field control_version | R3 |
| EMS-CTRL-024 | profile field control_version | R3 |
| EMS-CTRL-025 | profile field control_version | R3 |
| EMS-CTRL-026 | profile field control_version | R3 |
| EMS-CTRL-027 | profile field control_version | R3 |
| EMS-CTRL-028 | profile field control_version | R3 |
| EMS-CTRL-029 | profile field control_version | R3 |
| EMS-CTRL-030 | profile field control_version | R1, R3 |
| EMS-CTRL-031 | profile field control_version | R3 |
| EMS-CTRL-032 | profile field control_version | R3 |
| EMS-CTRL-033 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-034 | profile field control_version | R3 |
| EMS-CTRL-035 | profile field control_version | R3 |
| EMS-CTRL-036 | profile field control_version | R3 |
| EMS-CTRL-037 | profile field control_version | R3 |
| EMS-CTRL-038 | profile field control_version | R3 |
| EMS-CTRL-039 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-040 | profile field control_version | R3 |
| EMS-CTRL-041 | profile field control_version | R3 |
| EMS-CTRL-042 | profile field control_version | R1, R2, R3 |
| EMS-CTRL-043 | profile field control_version | R3 |
| EMS-CTRL-044 | profile field control_version | R3 |
| EMS-CTRL-045 | profile field control_version | R3 |
| EMS-CTRL-046 | profile field control_version | R3 |
| EMS-CTRL-047 | profile field control_version | R3 |
| EMS-CTRL-048 | profile field control_version | R3 |
| EMS-CTRL-049 | profile field control_version | R3 |
| EMS-CTRL-050 | profile field control_version | R3 |
| EMS-CTRL-051 | profile field control_version | R3 |
| EMS-CTRL-052 | profile field control_version | R1, R3 |
| EMS-CTRL-053 | profile field control_version | R3 |
| EMS-CTRL-054 | profile field control_version | R3 |
| EMS-CTRL-055 | profile field control_version | none |
| EMS-CTRL-056 | profile field control_version | none |
| EMS-CTRL-057 | profile field control_version | none |
| EMS-CTRL-058 | profile field control_version | none |
| EMS-CTRL-059 | profile field control_version | none |
| EMS-CTRL-060 | profile field control_version | none |
| EMS-CTRL-061 | profile field control_version | R3 |
| EMS-CTRL-062 | profile field control_version | R1, R3 |
| EMS-CTRL-063 | profile field control_version | R3 |
| EMS-CTRL-064 | profile field control_version | R3 |
| EMS-CTRL-065 | profile field control_version | R3 |
| EMS-CTRL-066 | profile field control_version | R3 |
| EMS-CTRL-067 | profile field control_version | R3 |
| EMS-CTRL-068 | profile field control_version | R3 |
| EMS-CTRL-069 | profile field control_version | R3 |
| EMS-CTRL-070 | profile field control_version | R3 |
| EMS-CTRL-071 | profile field control_version | R3 |
| EMS-CTRL-072 | profile field control_version | R3 |
| EMS-CTRL-073 | profile field control_version | R3 |
| EMS-CTRL-074 | profile field control_version | R3 |
| EMS-CTRL-075 | profile field control_version | R1, R3 |
| EMS-CTRL-076 | profile field control_version | R3 |
| EMS-CTRL-077 | profile field control_version | R3 |
| EMS-CTRL-078 | profile field control_version | R3 |
| EMS-CTRL-079 | profile field control_version | R1, R2, R2P, R3 |
| EMS-CTRL-080 | profile field control_version | R3 |

## EMSREQ-CATALOG-STATUS

- Gap: The catalog's classification_status and the scope registry's classification_status disagree. This is a request only: DEMO-0's condition-3 function never reads classification_status, and no condition changes.
- Missing authority: One EMS-authoritative classification status per control.
- Evidence:
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/control_catalog.yaml:03c9faa44af37860fe268a74bcb4468e8bfd34c4`
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/control_scope_registry.yaml:9e896688c58eedd9930f1f5a11acc48d14458934`
- EMS facts at the pin:
  - `catalog_classification_status_counts`: `{"PROVISIONAL": 80}`
  - `scope_registry_classification_status_counts`: `{"APPROVED": 80}`
- Rows: 1

| control | condition | candidate of |
|---|---|---|
| ALL CONTROLS | none (informational; changes no condition) | none |

## EMSREQ-CATALOG-LINEAGE

- Gap: The applicability authority's declared catalog sha256 differs from the sha256 of the catalog blob at the pin. This is a request only, and no condition changes.
- Missing authority: An applicability authority whose catalog lineage names the catalog at the pin, or an EMS statement of which catalog it was derived from.
- Evidence:
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/archive_assessment_applicability_authority.json:26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`
  - `62a8955dc28d9458cd1167fad314926e057c31fc:registry/control_catalog.yaml:03c9faa44af37860fe268a74bcb4468e8bfd34c4`
- EMS facts at the pin:
  - `archive_declared_catalog_sha256`: `"edd9b7c346159201f6d1444d69f439882cb771b4f576ed97969d90c1a4ccdaa7"`
  - `catalog_blob_sha256`: `"12bb1a9d2476e4b0208ff51f9296f51462395f01af8d0543ad3c7eae9f039477"`
- Rows: 1

| control | condition | candidate of |
|---|---|---|
| ALL CONTROLS | none (informational; changes no condition) | none |
