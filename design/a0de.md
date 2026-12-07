# Design a0de: Gate conditions

This design places the owner's rulings of 2026-12-06 on a gate's criteria (F29, [PLAN.md](../PLAN.md#findings)) in the method's texts. The owner reviewed it on 2026-12-07, and it carries the fifteen rulings of that review. The rulings S1 to S4 and C1 to C9 and their normative text, Part A of `tmp/GateCriteriaPlan.md`, fix the substance, and the design reopens none of it. It decides form: where each part lands, which rule refuses the fields before 0.5.0, what each view shows, and which corpus entries prove it.

- **SYNTAX.md.** The schema and the fields table gain `risk`, `conditions` and `guidance`. A short example shows one gate in each form, and the software gate set and the physical gates move to sections of their own, the set under its risk ladder (decisions 1 and 2).
- **README.md.** § Gates says what each field is, that the conditions bind the review and that the guidance binds no one. The minor-version bullet takes the three fields as its example (decisions 3 and 10).
- **VIEWS.md.** The gate definition's detail, the queue's detail for work and reviews, and the brief show the fields, and an authorisation owed shows those of the definition gate. Every one-line place keeps `criteria` (decision 4).
- **The schema.** `schemas/gates.schema.yaml` takes the fragment of A.0 unchanged.
- **The version rule.** G4 covers it, with an amended sentence and no new id: a project before 0.5.0 states none of the three fields, and a tool reads such a gate by its `criteria` alone (decisions 5, 6 and 7).
- **History.** The texts already say that a tool reads the files at the commit in view. One sentence in README.md and one clause in VIEWS.md name `gates.yaml`, and an entry fixes it (decision 8).
- **The physical gates.** A.3 replaces the two one-liners, and a project copies an entry whole after `function`.
- **Part A.** The owner corrects four places of the ruled text at this review (decisions 12 to 15), and Part A carries the corrections, so the drafts copy A.2 word for word.

The language rises to **0.5.0**, a minor version, in one raise.

| Draft | Carries |
|---|---|
| [`a0de/SYNTAX.md.diff`](a0de/SYNTAX.md.diff) | The schema fragment, the fields rows, the short example, § The software gate set (A.1 and A.2), § The physical gates (A.3), the version example |
| [`a0de/README.md.diff`](a0de/README.md.diff) | Two paragraphs in #gates, the example in #version, `0.5.0` and two anchors in #owners |
| [`a0de/VIEWS.md.diff`](a0de/VIEWS.md.diff) | The Gates fact, the gate definition's roles, parameters, detail level and example, the queue's detail level and example, the brief's part 1 and example |
| [`a0de/schemas-gates.schema.yaml.diff`](a0de/schemas-gates.schema.yaml.diff), [`a0de/schemas-version.yaml.diff`](a0de/schemas-version.yaml.diff) | The fragment of A.0, as `check.sh --write` copies it from SYNTAX.md; `0.5.0` |
| [`a0de/schemas-check.sh.diff`](a0de/schemas-check.sh.diff), [`a0de/schemas-README.md.diff`](a0de/schemas-README.md.diff) | The schemas' version accepts the umbrella's own, and need not equal it (decision 11) |
| [`a0de/corpus-RULES.md.diff`](a0de/corpus-RULES.md.diff) | The G4 row; the gates as a derived fact |
| [`a0de/corpus-README.md.diff`](a0de/corpus-README.md.diff) | The `gates[]` fact of `expected.yaml`; five entry rows; 84 invalid entries |
| [`a0de/corpus-check.py.diff`](a0de/corpus-check.py.diff) | The reference reading: minor 5, G4 with the fields and the version, the `gates` fact at the tip and at a ref |
| [`a0de/corpus/entries/`](a0de/corpus/entries/) | Five new entries and `version-minor-ahead`, which changes |

## 1. SYNTAX.md § `gates.yaml`

**The problem.** The section's schema (SYNTAX.md lines 104 to 112) refuses every field of a gate but four, and its fields table (line 149) calls `criteria` "the conditions a task meets to complete the gate". Its example (lines 172 to 201) is the software gate set in ten lines, the block a new project copies. A.2 runs to 142 lines, so the set no longer serves as the example of the file's form.

**The rule.** The section keeps its three headings and gains two:

- **Schema** takes A.0's fragment, three lines, with the four existing lines realigned.
- **Fields** takes A.0's four meanings in the table's own form, with its Required column: `criteria` Yes, the three others No. One paragraph follows: the fields belong to the language from 0.5.0, a stated list holds at least one item, and an item that holds a colon and a space stands in quotes.
- **Examples** becomes a whole file of two gates, 22 lines: `undefined` on one line with its criteria alone, and `unit` in full. It shows that both forms stand in one file.
- **The software gate set**, new, holds the two sentences that introduce the set today, then the risk ladder of A.1, then A.2 with `states` and `reasons` as they stand: one block to copy as `.tableaux/gates.yaml`.
- **The physical gates**, new, holds today's paragraph and A.3.

The heading "Examples" stays, so no anchor of the file moves. README.md#owners links to the two new anchors.

**Why two sections.** A reader learns the form from the short example and the table. The set stays one block that copies whole, which README.md#owners, F28's proposed command and each project's header comment point at, and a brief cites `SYNTAX.md#the-software-gate-set` rather than a line range inside an example.

**The risk ladder.** A.1 is ruled text that no row of the plan places. The design puts it above the set, since it says what the set encodes and where the physical gates sit, and README.md names no gate of any set. Its rows paraphrase six of A.2's `risk` lines, at `mockup`, `function`, `unit`, `integrate`, `validate` and `undefined`; both stand as ruled.

**Departures from Part A's wording.** None in any word: the set is Part A.2 as it stands after the owner's corrections of 2026-12-07 (decisions 12 to 15), its single quotes included. Two in form: the fields table gains the Required column that SYNTAX.md's tables carry, and the ladder gains the lead sentence "The set is a risk ladder."

**What tablo does today.** `buildGating` reads four fields of a gate (`internal/load/build.go:39–47`) into `model.Gate` (`internal/model/model.go:70–73`), and the embedded schema gives G4 for any other (`internal/validate/schema.go:231`). **Change,** in tablo's `3d4f`: the embedded schema, the model and the Loader take the three fields.

**The version effect.** Minor: fields appear that older content still satisfies.

**The alternative.** Keep one Examples section with A.2 in place. The reader then meets 142 lines before the first sentence about the physical gates, and nothing shows the one-line form that every existing project uses.

## 2. README.md

**The problem.** README.md#gates (line 111) describes gates, states and reasons and says nothing of what a gate asks. The plain default says "the gate's own criteria apply" (line 137), and nothing tells a reviewer which words bind.

**The rule.** #gates gains two paragraphs. The first gives the four fields and what binds:

> `conditions` lists the statements a reviewer checks to accept the gate's work, each one a statement the reviewer can accept or refuse, and `criteria` summarises them. `guidance` lists advice and examples that inform the work and bind no one. The conditions bind the review: the reviewer accepts or refuses the work at the gate on them, and refuses no work for a departure from the guidance.

It adds three consequences that the rulings imply and the texts need. A gate that states no conditions leaves its `criteria` as all its reviewer reads, which is the reading before 0.5.0. A junction's references still expand the criteria for one task. The method records the reviewer's acceptance of the gate and no verdict on one condition, and no rule reads a condition, so a status stays as valid as it was when its gate's conditions change. The second paragraph carries the version rule and the history (sections 5 and 6).

**The version.** README.md#version has one example today, "the trailer that 0.2.1 introduced" (line 107). It illustrates the subproject warning, J19, and it stands. No example of the three bullets names a version. The minor bullet (line 102) gains one: "as a gate's `risk`, `conditions` and `guidance` do at 0.5.0". The examples that state the current version change with it: `version.yaml` in #owners (line 74) and in SYNTAX.md (line 75).

**The text change.** [`a0de/README.md.diff`](a0de/README.md.diff).

**The alternative.** State the fields in SYNTAX.md alone. README.md gives the meaning of each structure, and "binds" is meaning, not form.

## 3. VIEWS.md

**The problem.** A.0 gives the views' rule by front end: "One-line views (the queue line, the gates table, the TUI) keep `criteria`; the Gates view, the queue's detail level and the agent brief show `risk`, `conditions` and `guidance`." VIEWS.md defines each view independently of any format, by level (VIEWS.md#levels), and "the TUI" is a tool whose queue pane `04c3` gives the fields.

**The rule.** A view shows the three fields where it shows a gate in full, and keeps `criteria` wherever it gives a gate one line. View by view:

| View | Glance | Detail | Provenance |
|---|---|---|---|
| Gate definition | Unchanged: symbol and name | Each gate's criteria, then its risk, conditions and guidance, each under its own name and only where the gate states it | Unchanged |
| Contributor work queue | Unchanged: kind, task, gate, model | A review owed, work ready and work waiting add the three fields of the gate the work reaches; an authorisation owed adds those of the definition gate, the first gate after `undefined`, whatever gate its status names; a reaffirmation keeps the criteria alone | The brief |
| The brief | | | Part 1 gives the criteria, then the three fields, and names the conditions as what the reviewer accepts or refuses and the guidance as advice that binds no one |

Every other view is unchanged. The task definition shows a task's junctions and keeps each gate's criteria where a front end prints it. Authority delegation, task assignment and the work-blockage tree name gates by key. The two tableaux show symbols. The history shows a status's gate. The audit lists a G4 as it lists any finding. The Gates fact gains the fields, so every view's data carries them and the levels decide who shows them.

**Why the definition gate.** An authorisation accepts the task's definition: README.md#junctions says "the definition stays this project's work and its authorisation reviews it" (line 148). The definition gate's conditions are therefore what the authority checks, at whatever gate the proposed task stands, and a task that a change returns to proposed at `design` owes the same check. The item keeps its own gate, the one its status names, with that gate's criteria. A reaffirmation confirms a status and reviews no work, so it keeps the criteria alone.

The conditions keep the file's order in every view, so a reviewer names one by its place. Keyed conditions stay outside the task.

**Examples.** The gate definition gains the `unit` gate at detail, the queue gains an authorisation owed at detail, with the `defined` gate's fields under the item's own gate, and the brief gains the gate part of a `design` brief under the 0.5.0 set. All three stand beside the examples from `1b6916e`, whose gates state their criteria alone.

**The text change.** [`a0de/VIEWS.md.diff`](a0de/VIEWS.md.diff). The Levels table (line 73) stays: its "conditions" now covers a requirement's and a gate's, and both show at detail.

**Stale mockups.** `docs/mockups/gates.md` and `gates.html` list each gate's criteria alone at detail. `docs/mockups/queue.md` and `queue.html` give the criteria alone in the detail and in the brief. They stay as drawn.

**What tablo does today.** The legend that every view carries holds each gate's key, symbol, name and criteria (`view/shared.go:37–42`, `internal/views/shared.go:100`), and the brief's gate embeds it (`view/queue.go:83`). `envelope.schema.yaml` defines both (lines 435 and 863). A queue item names its gate by key: the next gate for a review, ready or waiting item, and the gate the status names for an authorisation or a reaffirmation (`view/queue.go:19`). **Change,** in `3d4f`: both gate definitions gain three optional members. The legend then carries every gate's fields in order, so a front end applies the queue's rule from the item's kind: for an authorisation it takes the entry of the first gate after `undefined` from the legend, and for a review, ready or waiting item the entry of the item's gate. tablo's queue needs no new member.

**The alternative.** Show on every queue item the fields of the gate the item names. An authorisation and a reaffirmation name the gate the task has reached, so the conditions there describe finished work, and the authority would miss the conditions of the definition it accepts.

## 4. `schemas/gates.schema.yaml`

**The rule.** The file takes A.0's fragment unchanged: `risk` a non-empty string, `conditions` and `guidance` each a list of at least one non-empty string, all optional. [`a0de/schemas-gates.schema.yaml.diff`](a0de/schemas-gates.schema.yaml.diff) is what `sh schemas/check.sh --write` copies from the drafted SYNTAX.md.

**Two consequences.** The schema rejects `conditions: []`, so a gate with nothing to list leaves the field out. It rejects an item that YAML reads as a mapping, which is why one guidance item of `mockup` stands in single quotes (decision 12). The schema judges no version, so the version rule of section 5 belongs to the validator.

## 5. The version rule

**The problem.** The task's description says "a validator refuses them in a project before 0.5.0", and no rule says so. 0.4.0 set no precedent: its texts do not say whether a project at 0.3.x may state `reviewer: false`, `agents.yaml` or an unpinned entry, and tablo reads them at every version (`subprojects/tablo/design/cdb0.md:96`). The corpus's base still states 0.3.1 under entries that use those forms.

**The rule.** A project whose `version.yaml` states a language before 0.5.0 states none of the three fields. A validator rejects a gate there that states one, and a tool reads that gate by its `criteria` alone. The reason is agreement between readers: a tool of language 0.4 already rejects that gate, since its schema allows no other field, and a tool of 0.5 must read a 0.4.0 project as a tool of 0.4 does.

**The validator rule.** G4 covers it. No id is new.

- **Id and severity.** G4, error, as it stands.
- **The sentence.** "Each gate has `key`, `symbol`, `name`, `criteria`, each non-empty, and no other field but `risk`, a non-empty string, and `conditions` and `guidance`, each a list of at least one non-empty string; a project whose `version.yaml` states a language before 0.5.0 states none of the three."
- **The source.** The schema's gate item, and README.md#gates: "A project whose `version.yaml` states an earlier language states none of them: a validator rejects a gate there that states one".
- **Entries.** `gates-gate-missing-criteria`, which stands; `gates-conditions-empty` and `gates-conditions-before-language`, which are new.

The finding names `gates.yaml` and the gate. Each entry puts one deviation on a gate, as the corpus does elsewhere, so the corpus does not fix how many findings a gate with two faults draws.

**The scope.** The rule covers the three gate fields and nothing else. The forms of 0.4.0 stay readable at every version, as `cdb0` reads them, and a new finding, F30, records that the texts state no general rule (decision 7).

**What tablo does today.** A project at 0.4.0 whose gates state the fields draws G4 from the schema, one finding for each field: `gates-conditions-before-language` passes today. A project at 0.5.0 draws P4 and gives no view (`internal/model/version.go:13`). **Change,** in `3d4f`: `AcceptedMinor` becomes 5; a release `GateConditions = 0.5.0` joins `ModelTrailer` and `AgentIdentity` (`version.go:21–29`); `internal/validate` reports G4 for a gate that states a field while `Version.Before(GateConditions)`; and the views leave the fields out there.

**The version effect.** Minor.

**The alternative.** A new rule, G13. It names the cause apart from a malformed gate, at the cost of a second finding where a tool of 0.4 gives one, and RULES.md gains a row that restates the schema's reading at another version.

## 6. History

**The problem.** A view of a past commit must show that commit's gates. A project that raises to 0.5.0 has a history whose earlier commits state 0.4.0 and one-line gates.

**The rule.** The texts state it in general, in three places. README.md#junctions: "a tool reads the version at each commit, as it reads the files there". VIEWS.md's `ref` parameter: "The commit whose files and history are in view". The gate definition's parameters: "ref: the gates as they stand at that commit". The design adds one sentence to README.md#gates that names the file, and one clause to the gate definition's parameters:

> A tool reads `gates.yaml` at each commit, as it reads the version there, so a view of a commit before the project raised its language shows each gate as that commit states it.

**Example.** `gate-conditions-raised`: olive plans at 0.4.0 (C1), pat records `b2c9` at design (C2), and olive raises the language and states the design gate's fields (C3). At the tip the gate reads with its three fields. At the branch `before`, whose tip is C2, it reads by its criteria alone. Pat's status stands at the tip as C2 records it, and C3 is no event of `b2c9`.

**What tablo does today.** `tablo gates --ref before` on that entry reads C2's `gates.yaml` and `version.yaml` and gives the four gates. At the tip it refuses the version. **Change:** none beyond section 5; `3d4f`'s tests prove the reading.

**The version effect.** None of its own.

**The alternative.** Add no sentence. The reading then rests on a sentence about junctions, and the plan's § 6 lists it as a point still owed a check.

## 7. The physical gates

**The rule.** § The physical gates keeps today's paragraph and replaces its two one-liners with A.3: each gate with its criteria, its risk and three conditions, and no guidance. One sentence says what a project copies: "A project that adds one copies its entry whole into `gates`, after the `function` entry of the software gate set." A.3's entries carry the two-space indent of a list item under `gates:`, so they paste as they stand. The ladder's fifth row and the `function` gate's third guidance line already place them.

**Checked.** The set with both entries inserted after `function` validates against the drafted schema: twelve gates.

## What the tools read

| Task | Reads from this design |
|---|---|
| `3d4f` tablo, Language 0.5 | Section 4's schema, for its embedded copy. Section 5: minor 5, the release 0.5.0, G4's version reading and the criteria-alone reading before it. Section 3: the Gates fact, so both gate definitions of the envelope gain `risk`, `conditions` and `guidance` as optional members, absent where the gate states none. The queue gains no member for an authorisation's definition gate: the legend holds it. Section 6. The six entries, and the `gates` fact of `expected.yaml` at the top level and under `refs.<branch>`, which its conformance comparison must observe (`internal/conformance/compare_test.go:101`) |
| `5b01` tabloio | Section 3: the gate definition's detail, the queue's detail by item kind, the brief's part 1 with its two labels, and the conditions in file order. For an authorisation item it takes the definition gate's entry from the legend, the first gate after `undefined`, and prints its fields under that gate's line. The gates table and the queue line keep `criteria`. `gate-criteria-alone` is the project that prints as before |
| `4a42` tableaud | Section 3, the same three places for the gate page, the queue's detail and the brief it renders from tabloio. An authorisation item's detail takes the definition gate's entry from the legend. The tableau and every glance keep `criteria` |
| `04c3` tablotui | Section 3: the queue's detail pane by item kind, and the gate definition's detail where a pane shows it. For an authorisation item the pane takes the definition gate's entry from the legend. The grid and the queue's list keep `criteria` |

## Meeting points

No sibling works in this wave. Four neighbours read what the design fixes:

- **F27** stays open: nothing authorises a change to `gates.yaml`. The design gives the conditions no author and no review of their own.
- **F28** proposes a command that writes `gates.yaml`. It copies § The software gate set and § The physical gates, whose anchors are new.
- **Each project's adoption** (plan T8, P6) copies the set. Part A.2 and SYNTAX.md's block agree word for word after decisions 12 to 15, so either source gives the same file.
- **Parcelang's readings leaf** (plan § 5.3) reads the conditions one by one. The order of A.2 is the only name a condition has.

## Tests

| # | Entry | | Rule | Proves |
|---|---|---|---|---|
| T1 | `gate-conditions` | New | The Gates fact | At 0.5.0 a gate states any of the three fields: a risk alone, criteria alone on one line, all three, conditions alone. `gates` carries each field a gate states and no other, in order, and a quoted item reads as one string |
| T2 | `gates-conditions-before-language` | New | G4 | At 0.4.0 a gate that states `risk`, `conditions` or `guidance` is malformed: three gates, one field each, three findings |
| T3 | `gates-conditions-empty` | New | G4 | At 0.5.0 `conditions: []` fails the schema |
| T4 | `gate-criteria-alone` | New | The Gates fact | The base project at 0.5.0 with no new field gives no finding and the facts of 0.4.0: tree, authorisation, junctions, status, events, and each gate by its criteria alone |
| T5 | `gate-conditions-raised` | New | The Gates fact at a ref | Section 6: the tip reads the fields, `refs.before` reads the criteria alone, and the status recorded before the raise stands |
| T6 | `version-minor-ahead` | Changed | P4 | The project states 0.6.0, since minor 5 no longer exceeds the tool's |

`expected.yaml` gains one project-wide fact, `gates[]`: each gate in order with its `key` and `criteria`, and its `risk`, `conditions` and `guidance` where the gate states them. `refs.<branch>` takes the same fact, read from that tip's files.

**What I ran.** Everything ran in a clone of the umbrella at `c7c5abf` with the ten diffs applied and the submodules at their pins (tablo `e35657e`).

- `sh corpus/build.sh` builds all 125 entries; `gate-conditions-raised` has three commits.
- `python3 corpus/check.py`: "125 entries checked, 0 problems".
- `sh schemas/check.sh`: six schema files agree with SYNTAX.md, and "schemas/version.yaml accepts 0.4.0, which .tableaux/version.yaml states". `python3 schemas/load.py`: no problem.
- The drafted set validates against the drafted schema, alone and with both physical gates. SYNTAX.md's block holds Part A.2's block character for character, as the plan states it on 2026-12-07, and A.3's likewise; every line of A.1 and of A.0's fragment stands in it too.
- `go test -count=1 -run TestCorpus ./internal/conformance` with `TABLO_CORPUS` on the clone: four entries fail and 121 pass.

| Entry | tablo today |
|---|---|
| `gate-conditions` | Fails: P4, "the project states tableaux 0.5.0; the module accepts major 0 up to minor 4"; 13 mismatches in 14 facts |
| `gate-criteria-alone` | Fails: P4; 27 mismatches in 31 facts |
| `gate-conditions-raised` | Fails: P4; 17 mismatches in 18 facts |
| `gates-conditions-empty` | Fails: P4 in place of G4 |
| `gates-conditions-before-language` | Passes: three G4, from the schema of 0.4 |
| `version-minor-ahead` | Passes: P4 at 0.6.0 |

To read beneath the refusal, a scratch copy states 0.4.0 in the four failing entries. There `gate-criteria-alone` agrees on 42 of 43 facts and lacks only `gates`, which tablo does not yet observe: the project reads as at 0.4.0. `gate-conditions` and `gate-conditions-raised` draw one G4 for each field, which is section 5's refusal as a tool of 0.4 gives it.

**What I could not run.** No front end ran: tabloio, tableaud and tablotui read tablo's views, and tablo refuses 0.5.0. No tool rendered the VIEWS.md examples; they show content, not form.

## Implementation notes

**Order.** (1) SYNTAX.md, then `sh schemas/check.sh --write`, so the schema file is a copy. (2) README.md, VIEWS.md, `schemas/version.yaml`, `schemas/check.sh` and `schemas/README.md`. (3) RULES.md, the corpus README.md, `check.py` and the six entries. (4) Build the corpus and run `check.py` and both schema checks. (5) Add the dated entry to VIEWS.md's log of decisions, with the owner's answers below. One commit carries all of it, and the corpus tag for tablo's lock follows the merge.

**Files.** The ten that the drafts name, and `corpus/entries/`. `.tableaux/gates.yaml` and `.tableaux/version.yaml` of the umbrella do not change: plan T8 raises them after the tools release.

**The version.** `schemas/version.yaml` states 0.5.0. The five new entries state `language: 0.5.0`, and four of them carry a `version.yaml` at 0.5.0; `gates-conditions-before-language` carries 0.4.0. `version-minor-ahead` moves to 0.6.0. `corpus/base` stays at 0.3.1, and no other entry changes. `tableaux-tooling` keeps its tag until T8.

**tablo.** `3d4f` follows, as the table above gives it. Its design may start when this one records.

**The plan.** The design finds four points:

- **Part A.2 was not valid as first written.** The fifth guidance item of `mockup` holds `Process: How`, so YAML read the item as a mapping and G4 rejected the gate. Part A takes the quotes at this review (decision 12), so T8 and P6 copy a valid set.
- **`schemas/check.sh` holds the schemas and the umbrella at one version** (line 91). The plan raises the schemas at T2 and the umbrella at T8, and the snapshot action at `v0.2.0` cannot read 0.5.0 between them. The draft makes the check apply README.md#version's acceptance rule (decision 11).
- **The plan's T1 row cites "A.4"** for the schema and the fields table. Part A has A.0 to A.3, and A.0 holds them.
- **The umbrella's `gates.yaml` comment** says "The software gate set from SYNTAX.md". Between T2 and T8 it holds the set of 0.4.0.

**Findings.** PLAN.md's F29 turns to: "Resolved at `a0de`'s design (*date*): SYNTAX.md defines `risk`, `conditions` and `guidance` and gives the refined set under its risk ladder, README.md#gates says that the conditions bind the review and the guidance binds no one, G4 rejects the fields before 0.5.0, and `gate-conditions`, `gate-criteria-alone` and `gate-conditions-raised` fix what a tool derives." F27 and F28 stay open.

**A new finding.** The implementation adds F30 to PLAN.md#findings, after F29 (decision 7):

> - **F30 Nothing says whether a project may state a form of a later language.** The texts do not say whether a project whose `version.yaml` states one language may state a form that a later language introduces. Language 0.5.0 refuses a gate's `risk`, `conditions` and `guidance` in a project before 0.5.0 (G4), while `tablo` reads the forms of 0.4.0 at every version (`cdb0`'s design, D1) and the corpus's base states 0.3.1 under entries that use them. A later task decides the general rule and whether the base rises. No task yet.

**Left unresolved.** The word "condition" now names two things: a requirement's derived condition (README.md#tasks) and a gate's `conditions`. S1 rules the field's name, so the drafts write "a gate's conditions" and "requirement conditions" and rename nothing.

## Decisions at review

1. **SYNTAX.md takes two new sections.** A short example of both forms stays under "Examples", and § The software gate set and § The physical gates each hold a block that copies whole. The alternative keeps the 142 lines of A.2 as the example. Accepted by the owner on 2026-12-07, as stated.
2. **The risk ladder lands in SYNTAX.md,** above the set. The alternative leaves A.1 in the plan's record, since each gate's `risk` restates its row. Accepted by the owner on 2026-12-07, as stated.
3. **README.md#gates states three consequences:** a gate with no conditions leaves its `criteria` as all its reviewer reads; the method records no verdict on one condition; and a status stays as valid as it was when the conditions change. The alternative states the four fields and stops. Accepted by the owner on 2026-12-07, as stated.
4. **The views' rule goes by view and level, and names no tool.** The gate definition's detail, the queue's detail for a review owed, work ready and work waiting, and the brief show the fields. The design drew an authorisation and a reaffirmation with the criteria alone; the alternative shows the fields on every queue item. Decided by the owner on 2026-12-07: in the queue at detail, an authorisation owed shows the `risk`, `conditions` and `guidance` of the definition gate, the first gate after `undefined`, whatever gate its status names, since the authorisation reviews the definition and the definition gate's conditions are what the authority checks. A reaffirmation keeps the criteria alone, and the rest stands as drafted.
5. **G4 refuses the fields before 0.5.0,** as an error, with the amended sentence and README.md#gates as its source. The alternative is a new rule, G13. Accepted by the owner on 2026-12-07, as stated.
6. **A tool reads a gate of a project before 0.5.0 by its `criteria` alone,** beside the G4. The alternative shows the refused fields beside the error, as tablo reads 0.4.0's forms at every version. Accepted by the owner on 2026-12-07, as stated.
7. **The refusal covers the three gate fields alone.** The texts still do not say whether a project at 0.3.x may state a form of 0.4.0. The alternative is a general sentence in README.md#version, which makes errors of forms that tablo and the corpus's base accept today. Decided by the owner on 2026-12-07: the scope stands as drafted, and a finding records the gap: the implementation adds F30 to PLAN.md#findings, as the Implementation notes word it, and a later task decides the general rule and whether the base rises.
8. **One sentence and one clause name `gates.yaml` at a past commit,** and `gate-conditions-raised` fixes the reading. The alternative adds nothing, since three sentences already imply it. Accepted by the owner on 2026-12-07, as stated.
9. **`expected.yaml` gains the `gates[]` fact,** at the top level and under `refs.<branch>`. The alternative leaves the fields to each tool's golden files, and the corpus then proves the refusal alone. Accepted by the owner on 2026-12-07, as stated.
10. **The language rises to 0.5.0,** and the minor bullet of README.md#version takes the fields as its example. The alternative leaves the bullet without one. Accepted by the owner on 2026-12-07, as stated.
11. **`schemas/check.sh` requires that the schemas' version accepts the umbrella's,** not that the two are equal. The alternative raises the umbrella's `version.yaml` in the implementation commit, which fails the snapshot workflow and `tablo validate` until the tools release. Accepted by the owner on 2026-12-07, as stated; the umbrella raises its own version at T8.
12. **Part A.2, `mockup`, guidance 5.** The draft writes the ruled words inside single quotes: `- 'The mockup is scaffolding; … (Parnas and Clements, "A Rational Design Process: How and Why to Fake It", 1986)'`. The alternative rewords the citation to hold no colon and a space. Accepted by the owner on 2026-12-07, as stated: no word changes, and Part A.2 carries the quotes.
13. **Part A.2, `defined`, guidance 2.** The design kept "Revising an authorised task returns it to proposed (README.md#proposed-and-authorised-tasks), so a definition that has to change often was not ready" and raised two defects: the link is relative, so in a project that copies the set it names that project's own README.md, and README.md says a change returns the task to proposed only when its author is no authority. Decided by the owner on 2026-12-07, for the alternative: "A change to an authorised task by anyone but one of its authorities returns it to proposed (the Tableaux README.md, Proposed and authorised tasks), so a definition that has to change often was not ready". Part A.2 and the draft carry it.
14. **Part A.2, `release`, condition 1.** The design kept "the release's approver approves each" and noted that README.md#roles defines no approver. Decided by the owner on 2026-12-07, for the alternative: "The documentation describes every released variant, and the junction's reviewer, or its contributor where it has none, approves each". Part A.2 and the draft carry it.
15. **Part A.2, `defined`, condition 6.** The design kept "The junctions record each gate that does not apply and each gate the task hands to a subproject" and noted that a task file states only the junctions that depart from what it inherits (README.md#junctions), so a reviewer who reads the condition by the file refuses a task whose parent exempts the gate. Decided by the owner on 2026-12-07, for the alternative: "The junctions, the task's own or those it inherits, record each gate that does not apply and each gate the task hands to a subproject". Part A.2 and the draft carry it.
