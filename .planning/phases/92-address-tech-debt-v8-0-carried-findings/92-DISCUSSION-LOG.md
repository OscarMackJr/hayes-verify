# Phase 92: Address Tech Debt: v8.0 Carried Findings - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md. This log keeps the alternatives that were offered.
> It is also the verbatim source the D92-13 ruling record quotes.

**Date:** 2026-12-19
**Phase:** 92-address-tech-debt-v8-0-carried-findings
**Areas discussed:** Code fixes in scope, Remaining review findings, Older carries, Re-verification after fixes
(all four offered were selected)

All selections below are verbatim. There were no free-text notes.

---

## Code fixes in scope

### Surrogate (CR91-WR-01)
| Option | Description | Selected |
|--------|-------------|----------|
| Refuse Cs too (Recommended) | Add Cs to the refused categories, so both approver_problem and approval_problem refuse it. A named test plants a lone surrogate and asserts a coded refusal and no crash, and it is seen RED first. | ✓ |
| Refuse Cs, Co and Cn | Also refuse private-use and unassigned code points. Stricter, but it changes what typed names are accepted beyond what the finding asked for. | |
| Carry it | No fix. The typing path cannot produce a surrogate, so leave it as disclosed debt for the next milestone. | |

### Crash pin (AUD80-2)
| Option | Description | Selected |
|--------|-------------|----------|
| Update the pin (Recommended) | Name the demo6_console -> run_service_entry reach in TRACKED_SRC_ENTRY_REACH, as the assertion message asks, so the test goes green and still catches any other new reach. | ✓ |
| Keep it red, carried | Leave the test red as an accepted red into the next milestone, under a new recorded ruling. | |

### Origin review (AUD80-3)
| Option | Description | Selected |
|--------|-------------|----------|
| One review round (Recommended) | One gsd-code-review over the 15f80457d7 diff together with the Phase 92 fixes. A Critical gets a gap plan; Warnings and Info are disclosed and carried, under the R86-STOP-01 stopping rule. | ✓ |
| Accept unreviewed | Record a ruling that the two existing server tests (:1389, :1433) are enough, with no review. | |

### WR-02
| Option | Description | Selected |
|--------|-------------|----------|
| Yes, add the test (Recommended) | Add a named test that a held result for another run id is not shown. No src change unless the test finds a bug. | ✓ |
| Treat with the rest | Decide it with the remaining review findings in the next area. | |

---

## Remaining review findings

### CHECK91 (18 findings)
| Option | Description | Selected |
|--------|-------------|----------|
| Accept, checker is spent (Recommended) | One ruling accepts all 18, because CHECK91 classified its one run and nothing reruns it. A future end-suite checker starts from a successor, as in v7.2, not from CHECK91. | ✓ |
| Carry to the next checker | Carry them as known flaws that the next milestone's end-suite checker must not inherit. | |
| Fix in CHECK91 | Fix them in place, even though it will not run again. This risks the kind of review loop R86-STOP-01 was ruled to stop. | |

### Console IN (15 items)
| Option | Description | Selected |
|--------|-------------|----------|
| Triage, fix most, rule rest (Recommended) | Research proposes FIX or ACCEPT for each item. The FIX items are fixed, each with a named test. The proposed ACCEPTs go to you in one blocking sitting; an agent never records an accept. | ✓ |
| Fix all 15 | Every item gets a fix and a named test, whatever its size. | |
| Carry all 15 | None are fixed here; all are carried to the next milestone as disclosed debt. | |

### G2I-03
| Option | Description | Selected |
|--------|-------------|----------|
| Stays accepted (Recommended) | The disposition table cites D89-02. No new ruling and no code. | ✓ |
| Reopen and fix | Treat it as a fix candidate alongside the console Info items. | |

### Disposition proof
| Option | Description | Selected |
|--------|-------------|----------|
| Table plus a command check (Recommended) | One disposition table maps each AUD80 id and each finding id to its fix commit and test, or to its ruling. A named command counts the rows against the audit's id list, and it must report nothing missing. No new self-tested checker script. | ✓ |
| Checker script, v7.2 style | A self-tested checker script like v7.2-END-DISPOSITION-CHECK. More rigour, but more review surface. | |

---

## Older carries

### R7-IN and section E
| Option | Description | Selected |
|--------|-------------|----------|
| Accept and close (Recommended) | Record them as accepted residuals in one ruling, with no file they cite edited. Two carries with no fix suggest no one will ever take them up; this ends the chain. | ✓ |
| Carry again | List them in the v8.0 Known Gaps for the next milestone, as v7.2 C5 did. | |
| Triage like console IN | Research proposes FIX or ACCEPT for each of the 49 ids; fix the FIX ones here. This is the largest option. | |

### RCKEY-02 Carried list
| Option | Description | Selected |
|--------|-------------|----------|
| Pin them with a test (Recommended) | Do not fix the sites. Add a named test that lists the 9 known rows and fails if one is fixed (so the list must be updated) or a new one appears. The carry becomes enforced. | ✓ |
| Fix all 9 | Give each site a coded refusal, as Phase 87 did for the 11 keys. This means src changes in demo5_read_model.py. | |
| Accept, no test | Record them as accepted residuals. | |

### Record notes (AUD80-4, AUD80-5)
| Option | Description | Selected |
|--------|-------------|----------|
| Note at close, no edit (Recommended) | List each in the v8.0 close rulings as noted and disclosed. No record or SUMMARY is edited and nothing is backfilled, as v7.2 C8 did. | ✓ |
| Rule each separately | Ask a separate close question for each note, at the v8.0 close. | |

---

## Re-verification after fixes

| Option | Description | Selected |
|--------|-------------|----------|
| Re-run touched shards (Recommended) | The D86-06 route: re-run only the governed shards whose files changed, against the FROZEN1 classification, with each pre-existing red already ruled. The crash-matrix red must now pass. | ✓ |
| Targeted tests only | Run only the named tests per plan. The cheapest option, but there is no governed evidence after FROZEN1. | |
| Full six-shard suite | One full governed pass of about 5.5 h at a new frozen commit. | |

---

## Claude's Discretion

- The plan split and wave order, the shape of the RCKEY-02 pin test, and the disposition-table command.

## Deferred Ideas

- The v8.0 milestone close; a successor end-suite checker.
