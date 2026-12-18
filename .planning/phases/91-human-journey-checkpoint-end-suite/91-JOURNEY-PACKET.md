# Phase 91 journey packet (RCEND-01)

**Agent-written. Recommendations only; this packet rules on nothing.**

**Console source commit:** 4d17f8077e7ae84cd5cf7f1f4b2f8b95f4904eaa
**CR90G-IN-01:** fixed under R91-F01
**Workspace:** C:/temp/v80-p91/workspace

This is the script for your walk of the DEMO-6 Review Console in a real browser (D91-02). Every step
and every refusal below was driven through the console's own request handler, in process and with no
socket, by `91-JOURNEY-CHECK.py.txt --rehearse` (D91-05) before this packet was committed. The
rehearsal table at the end is what it drove. Your judgement of the journey, the keyboard flow, the
focus, the contrast and the usability is yours; the agent only prepared this script.

## Before you start

- **Fixture notice (D89-10).** Every page before a run says, in bold:
  "The fixture corpus is evaluated whatever target is typed. The target repository and commit are recorded as typed; nothing compares them with the fixture corpus."
  So the target you type is only recorded. Suggested values (agent pick): target repository
  `https://github.com/example/placeholder`, commit `0123456789abcdef0123456789abcdef01234567`.
- **Workspace.** The console creates `C:/temp/v80-p91/workspace` on launch. The folder must not exist
  before you launch (its parent `C:/temp/v80-p91` already exists). Nothing in it belongs to the
  repository.
- **Corpus.** Walk with corpus `clean`.
- **Browser.** One browser, your usual one (D91-04). You will be asked its name and version first.
- **favicon.** The browser asks for `/favicon.ico`; the console window logs `console 404` for it.
  That is expected and is not one of the refusals below.
- **Do not paste** the printed address, or anything after `?token`, into the chat.

## Launch (your own PowerShell window, never `!`)

The console runs only in your own PowerShell window (D91-06). No agent starts, holds or stops it.
In a new PowerShell window:

```
cd C:\temp\standars\hayes-verify
```

```
.venv\Scripts\python.exe -m hayes_verify.demo6_console_server --workspace C:/temp/v80-p91/workspace
```

`--port N` may be added (never 80). The console prints one address of the form
`http://127.0.0.1:<port>/?token=<value>`; open it in your browser. To stop the console, press Ctrl+C
in that window; it prints `console stopped`. The console must be stopped before the freeze: a running
console is a venv Python process and fails the suite precheck's venv check.

## The one-hour window

Start the run within one hour of Approve (D88-11). A Start after one hour is answered
`CONSOLE_RUN_ANSWERED` with reason `SVC_AUTHORIZATION_EXPIRED`, not a sealed run. If that happens,
create a new review and walk again from S01.

## Journey

Each step names the action, then what you should see (`Expect:`), a keyboard-only note (`Keyboard:`)
and what to judge for contrast (`Contrast:`). The thin line at the top of every page reads "Fixture
run: no material was retained from the target".

### S00 -- Open the printed address

- Action: open the address the console printed.
- Expect: the browser lands on `http://127.0.0.1:<port>/`; the address bar no longer shows the token
  (the console moved it into a cookie and answered 303 to `/`). The page is New review (S01).
- Keyboard: none on this step; check the address bar shows no `?token` part.
- Contrast: none on this step.

### S01 -- New review

- Action: fill Target repository, Commit and Corpus `clean`.
- Expect: heading "New review", the bold fixture notice, the three labelled fields and a "Create
  review" button.
- Keyboard: Tab moves Target repository, Commit, Corpus, Create review in that order; each shows a
  visible focus ring; arrow keys change Corpus; Enter in a text field or on the button submits.
- Contrast: judge the labels, the field text, the bold notice and the button text against their
  backgrounds.

### S02 -- Create the review

- Action: activate "Create review".
- Expect: the console answers 303 and the browser shows Target and classification (S03) at an
  address `/reviews/REVIEW-...`.
- Keyboard: activate the button with Enter or Space; focus lands at the top of the new page.
- Contrast: none beyond S03.

### S03 -- Target and classification

- Action: read the page, then follow "Review plan".
- Expect: heading "Target and classification", the review id, the target and commit as typed, corpus
  `clean`, "The repository address and the commit both match the shape a run request requires.", the
  fixture package kind `DEMO3_FIXTURE_RUN_PACKAGE`, and a "Review plan" link.
- Keyboard: Tab reaches the "Review plan" link with a visible focus ring; Enter follows it.
- Contrast: judge the definition list text and the link.

### S04 -- Review plan

- Action: read the plan, then follow "Authorization".
- Expect: heading "Review plan", "The review evaluates the approved profile's 21 controls, in this
  order. There is nothing to choose.", the 21 controls, the profile digest and EMS commit, and an
  "Authorization" link.
- Keyboard: Tab reaches the "Authorization" link; Enter follows it.
- Contrast: judge the control list and the digest lines.

### S05 -- Authorization

- Action: type an approver name in Approver (plain letters and spaces, for example your own name).
- Expect: heading "Authorization", the review id and its authorization id, an Approver field with an
  "Approve" button, a "Start fixture run" button, and "Run: Not started: no run is recorded for this
  review in the store."
- Keyboard: Tab moves Approver, Approve, Start fixture run in that order, each with a visible focus.
- Contrast: judge the field, both buttons and the "Not started" line.

### S06 -- Approve

- Action: activate "Approve".
- Expect: the console answers 303 back to Authorization, which now shows Approver (your name) and
  "Approved at" with a UTC time, and no Approver field or Approve button; "Start fixture run" stays.
- Keyboard: Enter or Space on Approve; after the reload Tab reaches "Start fixture run".
- Contrast: judge the Approver and Approved at lines.

### S07 -- Start

- Action: activate "Start fixture run" (within one hour of S06).
- Expect: the console answers 303 and the browser shows Run status (S08) at `/runs/SVC-...`. The run
  takes a moment.
- Keyboard: Enter or Space on "Start fixture run".
- Contrast: none beyond S08.

### S08 -- Run status

- Action: read the page, then follow "Results".
- Expect: heading "Run status", the run id, target, commit, Controls 21, "Recorded events" 0001
  RECEIVED to 0007 SEALED, the run label, and the links Results, Export, Start result and Runs.
- Keyboard: Tab moves Results, Export, Start result, Runs, each with a visible focus; Enter follows.
- Contrast: judge the event list, the run label and the four links.

### S09 -- Results

- Action: follow the first control link (EMS-CTRL-009).
- Expect: heading "Results", the run id and label, 21 rows each with a control link, Outcome and
  Outcome display, then the links Run status, Export and Runs.
- Keyboard: Tab walks the 21 control links in order, then Run status, Export, Runs; Enter follows.
- Contrast: judge the Outcome and Outcome display text and the links.

### S10 -- Control detail

- Action: read the page, then go back to Run status and follow "Export" (or use Back to Results and
  its Export link).
- Expect: heading "Control detail", Control EMS-CTRL-009, Outcome PASS, Evidence origin "synthetic
  fixture", "Synthetic fixture evidence -- not a finding about the target", "Mismatch detail",
  "Cited records", and the links Results, Run status and Runs.
- Keyboard: Tab reaches Results, Run status, Runs; Enter follows.
- Contrast: judge the definition list, the preformatted blocks and the links.

### S11 -- Export

- Action: read the page.
- Expect: heading "Export", "The report and the results JSON of this run are offered as downloads.",
  links "Report (report.md)" and "Results (results.json)", then Run status and Runs.
- Keyboard: Tab moves Report (report.md), Results (results.json), Run status, Runs; Enter follows.
- Contrast: judge the sentence and the two download links.

### S12 -- Download report.md

- Action: activate "Report (report.md)".
- Expect: the browser downloads (or offers to save) a file named `report.md`; opened in a text
  editor it starts with `# Run report`. The page itself does not change.
- Keyboard: Enter on the link starts the download; dismiss any download prompt by keyboard.
- Contrast: no console page to judge beyond S11 (the download prompt is the browser's own).

### S13 -- Download results.json

- Action: activate "Results (results.json)".
- Expect: the browser downloads a file named `results.json`; it is JSON and holds a `"controls"`
  list of 21 rows. The page itself does not change.
- Keyboard: Enter on the link starts the download.
- Contrast: no console page to judge beyond S11.

## Refusal set

Four cases (D91-03, agent pick of the set). Each must show the coded-refusal page: heading
"Refused", the code in a code block and one fixed sentence, never a traceback. A refusal page offers
links back only where the console has somewhere safe to send you.

### RF1 -- Start without an approval

- Action: open `http://127.0.0.1:<port>/`, create a second review as in S01-S02, follow Review plan
  and Authorization, then activate "Start fixture run" without approving.
- Expect: 409, "Refused", `CONSOLE_APPROVAL_MISSING`, "This review has no approval yet. Approve it
  first."

### RF2 -- A malformed run id in the address

- Action: type `http://127.0.0.1:<port>/runs/SVC-xyz` in the address bar.
- Expect: 404, "Refused", `CONSOLE_ROUTE_UNKNOWN`, "The console has no page at that address."

### RF3 -- An unknown control id in the address

- Action: from the S10 Control detail address, change the end to `/controls/EMS-CTRL-999` (not one
  of the run's 21 controls).
- Expect: 404, "Refused", `CONSOLE_CONTROL_UNKNOWN`, "The control is not one of this run's
  controls.", with links Run status and Runs.

### RF4 -- No cookie (a private window)

- Action: open a private window of the same browser and type `http://127.0.0.1:<port>/` with no
  `?token` part (this replaces the foreign-Host case, which a browser cannot send).
- Expect: 403, "Refused", `CONSOLE_TOKEN_REFUSED`, "The request did not carry this launch's access
  token. Use the address the console printed." Close the private window afterwards.

Not in the set (agent pick): a bad target shape and an approver with a control character, because
neither shows the coded-refusal page on the walked path (each answers 422 with a field error beside
the field); a foreign Host header, swapped for RF4 as D91-03 allows.

## The questions you will be asked

First a browser prompt: the name and version of the browser you walked with, in your own words. Then
three questions, each through its own AskUserQuestion, each offering Pass, Fail-fix and
Accept-with-note (D91-07, D91-08):

1. **Journey:** all eight screens work end to end (S00-S13), and the refusal set shows coded pages
   (RF1-RF4).
2. **Accessibility:** keyboard flow, focus visibility and contrast.
3. **Usability.**

Pass closes a question. Fail-fix opens a gap plan; after the fix only the failed part is re-walked
and that question re-asked; earlier Passes stand (D91-09). Accept-with-note records a known issue in
your own words. A recommendation is never a ruling, and the agent writes no ruling field.

## Rehearsal table

Read by `91-JOURNEY-CHECK.py.txt --rehearse`. `Path` and `Expect` use the placeholders `{token}`,
`{review}`, `{review2}`, `{run}` and `{control}`, filled from the `Location` headers and from the
first control link of S09. Each `Expect` item is a backticked literal: a body substring,
`header:<Name>: <value substring>`, `header=<Name>: <exact value>`, or `not:<body substring>`.
Rows S06v, RF1a and RF1b are the page reloads and setup requests a browser makes between steps.

| Row | Method | Path | Body | Status | Expect |
|-----|--------|------|------|--------|--------|
| S00 | GET | `/?token={token}` | - | 303 | `header=Location: /`; `header:Set-Cookie: hv_console_token_8080=`; `header:Set-Cookie: ; HttpOnly; SameSite=Strict; Path=/` |
| S01 | GET | `/` | - | 200 | `<h1>New review</h1>`; `The fixture corpus is evaluated whatever target is typed.`; `<form method="post" action="/reviews">`; `Create review` |
| S02 | POST | `/reviews` | `target_repository=https://github.com/example/placeholder&commit_sha=0123456789abcdef0123456789abcdef01234567&corpus=clean` | 303 | `header:Location: /reviews/REVIEW-` |
| S03 | GET | `/reviews/{review}` | - | 200 | `<h1>Target and classification</h1>`; `<dd>https://github.com/example/placeholder</dd>`; `<dd>clean</dd>`; `DEMO3_FIXTURE_RUN_PACKAGE`; `href="/reviews/{review}/plan"` |
| S04 | GET | `/reviews/{review}/plan` | - | 200 | `<h1>Review plan</h1>`; `21 controls`; `There is nothing to choose.`; `href="/reviews/{review}/authorize"` |
| S05 | GET | `/reviews/{review}/authorize` | - | 200 | `<h1>Authorization</h1>`; `action="/reviews/{review}/approve"`; `<label for="approver">Approver</label>`; `Start fixture run`; `Not started` |
| S06 | POST | `/reviews/{review}/approve` | `approver=Ada Lovelace` | 303 | `header=Location: /reviews/{review}/authorize` |
| S06v | GET | `/reviews/{review}/authorize` | - | 200 | `<h1>Authorization</h1>`; `<dd>Ada Lovelace</dd>`; `Approved at`; `not:action="/reviews/{review}/approve"`; `action="/reviews/{review}/start"` |
| S07 | POST | `/reviews/{review}/start` | - | 303 | `header:Location: /runs/SVC-` |
| S08 | GET | `/runs/{run}` | - | 200 | `<h1>Run status</h1>`; `0007 SEALED`; `href="/runs/{run}/results">Results</a>`; `href="/runs/{run}/export">Export</a>`; `href="/reviews/{review}/result">Start result</a>`; `href="/runs">Runs</a>` |
| S09 | GET | `/runs/{run}/results` | - | 200 | `<h1>Results</h1>`; `href="/runs/{run}/controls/EMS-CTRL-009"`; `Outcome display` |
| S10 | GET | `/runs/{run}/controls/{control}` | - | 200 | `<h1>Control detail</h1>`; `<dd>{control}</dd>`; `Synthetic fixture evidence -- not a finding about the target`; `Mismatch detail`; `Cited records` |
| S11 | GET | `/runs/{run}/export` | - | 200 | `<h1>Export</h1>`; `href="/runs/{run}/export/report.md">Report (report.md)</a>`; `href="/runs/{run}/export/results.json">Results (results.json)</a>` |
| S12 | GET | `/runs/{run}/export/report.md` | - | 200 | `header=Content-Type: text/markdown; charset=utf-8`; `header=Content-Disposition: attachment; filename="report.md"`; `# Run report` |
| S13 | GET | `/runs/{run}/export/results.json` | - | 200 | `header=Content-Type: application/json`; `header=Content-Disposition: attachment; filename="results.json"`; `"controls"` |
| RF1a | POST | `/reviews` | `target_repository=https://github.com/example/placeholder&commit_sha=0123456789abcdef0123456789abcdef01234567&corpus=clean` | 303 | `header:Location: /reviews/REVIEW-` |
| RF1b | GET | `/reviews/{review2}/authorize` | - | 200 | `<h1>Authorization</h1>`; `action="/reviews/{review2}/approve"` |
| RF1 | POST | `/reviews/{review2}/start` | - | 409 | `<h1>Refused</h1>`; `<code>CONSOLE_APPROVAL_MISSING</code>`; `This review has no approval yet. Approve it first.` |
| RF2 | GET | `/runs/SVC-xyz` | - | 404 | `<h1>Refused</h1>`; `<code>CONSOLE_ROUTE_UNKNOWN</code>`; `The console has no page at that address.` |
| RF3 | GET | `/runs/{run}/controls/EMS-CTRL-999` | - | 404 | `<h1>Refused</h1>`; `<code>CONSOLE_CONTROL_UNKNOWN</code>`; `The control is not one of this run`; `href="/runs/{run}">Run status</a>` |
| RF4 | GET | `/` | - | 403 | `<h1>Refused</h1>`; `<code>CONSOLE_TOKEN_REFUSED</code>`; `Use the address the console printed.` |
