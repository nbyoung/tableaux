# Tableaux syntax

This document defines the syntax of each [Tableaux](README.md) file. Each section gives the file's schema (JSON Schema 2020-12, written in YAML), a field summary and an example.

- [Layout](#layout)
- [`version.yaml`](#versionyaml)
- [`gates.yaml`](#gatesyaml)
- [`agents.yaml`](#agentsyaml)
- [`tasks/<id>.yaml`](#tasksidyaml)
- [`status/<id>.yaml`](#statusidyaml)
- [History](#history)
- [Commit trailers](#commit-trailers)

## Layout

A Tableaux project is the `.tableaux` directory at the root of its Git repository, or under a directory of the repository for a project that shares it ([README.md](README.md#junctions)). A tool run in a directory reads the nearest `.tableaux` at or above it, up to the repository's root, as Git finds `.git`.

```
.tableaux/
├── version.yaml      # the Tableaux version the other files follow
├── gates.yaml        # the gating structure
├── agents.yaml       # the identities that are agents; optional
├── tasks/
│   ├── a1c0.yaml     # one file per task, named by the task id
│   ├── 4e2b.yaml
│   └── …
└── status/
    ├── 9f31.yaml     # one file per leaf task with a status, named by the task id
    └── …
```

| Path                          | Naming                                                                      |
|-------------------------------|-----------------------------------------------------------------------------|
| `.tableaux/`                  | Fixed; one per project, at the repository's root or under a directory of it |
| `version.yaml`, `gates.yaml`  | Fixed                                                                       |
| `agents.yaml`                 | Fixed; optional                                                             |
| `tasks/<id>.yaml`             | `<id>` is the task id: four lowercase hexadecimal digits chosen at random, `^[0-9a-f]{4}$` |
| `status/<id>.yaml`            | `<id>` is the id of a leaf task                                             |

Every file is YAML: one document of plain mappings, sequences and scalars, where a mapping states each key once. A tool reports a file that is not YAML, a key stated twice, and a YAML feature beyond these. It reads no task or status from a file that is not YAML; from a file that states a key twice or uses such a feature it reads the first statement of the key and the first document; and it reads every other file; it leaves any other path under `.tableaux` unread and warns ([RULES.md](corpus/RULES.md#reading-a-file)).

History has no file: a tool derives it from the Git log (see [History](#history)).

## `version.yaml`

The version file states the Tableaux language version that the other files follow, and names the trunk.

### Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
$id: tableaux/version.schema.yaml
type: object
required: [tableaux]
additionalProperties: false
properties:
  tableaux:
    type: string
    pattern: "^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)$"
  trunk:
    type: string
    minLength: 1
```

### Fields

| Field      | Required | Meaning                                                          |
|------------|----------|------------------------------------------------------------------|
| `tableaux` | Yes      | The semantic version (`major.minor.patch`) of the Tableaux language |
| `trunk`    | No       | The branch on which the project accepts tasks and statuses; defaults to the remote's default branch ([README.md](README.md#project)) |

### Example

```yaml
tableaux: 0.5.0
trunk: main
```

## `gates.yaml`

The gating file defines the ordered gates every task passes through, the states a task takes at its current gate, and the reasons that explain a state.

### Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
$id: tableaux/gates.schema.yaml
type: object
required: [gates, states]
additionalProperties: false
$defs:
  key:
    type: string
    pattern: "^[a-z][a-z0-9_-]*$"
  symbol:
    type: string
    minLength: 1
properties:
  gates:
    type: array
    minItems: 2
    prefixItems:
      - properties: { key: { const: undefined } }
    items:
      type: object
      required: [key, symbol, name, criteria]
      additionalProperties: false
      properties:
        key:        { $ref: "#/$defs/key" }
        symbol:     { $ref: "#/$defs/symbol" }
        name:       { type: string, minLength: 1 }
        criteria:   { type: string, minLength: 1 }
        risk:       { type: string, minLength: 1 }
        conditions: { type: array, minItems: 1, items: { type: string, minLength: 1 } }
        guidance:   { type: array, minItems: 1, items: { type: string, minLength: 1 } }
  states:
    type: array
    minItems: 2
    allOf:
      - contains: { properties: { key: { const: undefined }, severity: { const: 0 } } }
      - contains: { properties: { key: { const: complete },  severity: { const: 0 } } }
    items:
      type: object
      required: [key, symbol, severity, synopsis]
      additionalProperties: false
      properties:
        key:      { $ref: "#/$defs/key" }
        symbol:   { $ref: "#/$defs/symbol" }
        severity: { type: integer, minimum: 0 }
        synopsis: { type: string, minLength: 1 }
  reasons:
    type: array
    items:
      type: object
      required: [key, symbol, synopsis]
      additionalProperties: false
      properties:
        key:      { $ref: "#/$defs/key" }
        symbol:   { $ref: "#/$defs/symbol" }
        synopsis: { type: string, minLength: 1 }
```

### Fields

`gates` (required) lists the gates in the order tasks pass through them. The first gate is always `undefined`.

| Field        | Required | Meaning                                                                                |
|--------------|----------|----------------------------------------------------------------------------------------|
| `key`        | Yes      | A unique identifier that other files use to name the gate                              |
| `symbol`     | Yes      | The emoji that labels the gate's column in a view                                      |
| `name`       | Yes      | The gate's human-readable name                                                         |
| `criteria`   | Yes      | A one-line summary of the conditions a task meets to complete the gate                 |
| `risk`       | No       | The dominant risk the gate retires                                                     |
| `conditions` | No       | The statements a reviewer checks to accept the gate's work; `criteria` summarises them |
| `guidance`   | No       | Advice and examples that inform the work and bind no one                               |

`risk`, `conditions` and `guidance` belong to the language from 0.5.0: a project whose `version.yaml` states an earlier language states none of them ([README.md](README.md#gates)). A gate that states `conditions` or `guidance` lists at least one item, so a gate with nothing to list leaves the field out. Each item is one YAML string: an item that holds a colon followed by a space stands in quotes, since YAML otherwise reads it as a mapping and the schema rejects it.

`states` (required) lists the states a task takes with respect to its current gate. It always includes `undefined`, the state at the `undefined` gate, and `complete`, the state at the last applicable gate, both with severity `0`.

| Field      | Required | Meaning                                                                          |
|------------|----------|----------------------------------------------------------------------------------|
| `key`      | Yes      | A unique identifier that status records use to name the state                    |
| `symbol`   | Yes      | The emoji a view shows in the task's current gate cell                           |
| `severity` | Yes      | The state's rank in roll-up; the higher value prevails. `0` marks a state that roll-up sets aside |
| `synopsis` | Yes      | A one-line description of the state                                              |

`reasons` (optional) lists the reasons that supplement a task's state, typically for the `at_risk` and `stalled` states.

| Field      | Required | Meaning                                                          |
|------------|----------|------------------------------------------------------------------|
| `key`      | Yes      | A unique identifier that status records use to name the reason   |
| `symbol`   | Yes      | The emoji a view shows beside the state symbol                   |
| `synopsis` | Yes      | A one-line description of the reason                             |

The key `review` is reserved. A project need not define it, but one that does gives it the meaning [README.md](README.md#gates) fixes: the contributor has handed the next junction's work to its reviewer. Its symbol is 👓 by convention.

A symbol is best one code point that a terminal draws as an emoji by itself, as every symbol of the gate sets below is. A symbol that needs the variation selector U+FE0F after a narrow character, as ⚙️ does, has no width that terminals agree on, so a tool that draws text in columns writes it without the selector, as the plain character.

### Examples

A gate states its `criteria` alone, on one line, or adds any of `risk`, `conditions` and `guidance`. Both forms stand in one file, and this file of two gates shows one of each.

```yaml
# gates.yaml — two gates, one in each form
gates:
  - { key: undefined, symbol: ❔, name: Undefined, criteria: No one has started work on the definition }
  - key: unit
    symbol: 📏
    name: Unit test
    criteria: All prescribed unit tests pass
    risk: A component does not meet its own specification
    conditions:
      - Every defined unit test passes in every execution environment, target and hardware configuration the design defines
      - Every defined unit test runs; the reviewer accepts each one skipped, disabled or waived
      - The tests run against the artefacts and pinned versions the implementation gate produced
    guidance:
      - A configuration left untested here moves its risk to integration

states:
  - { key: undefined, symbol: ⚪, severity: 0, synopsis: The work has not yet been defined }
  - { key: nominal,   symbol: 🟢, severity: 1, synopsis: The work is proceeding as expected }
  - { key: complete,  symbol: ✅, severity: 0, synopsis: All deliverables satisfy their requirements }

reasons:
  - { key: review, symbol: 👓, synopsis: The work waits for its reviewer }
```

A project does not write its gates from nothing: it copies the software gate set below, and adds the physical gates where it needs them.

### The software gate set

The software gate set suits a project whose deliverable is software, as most are. Copy it as `.tableaux/gates.yaml`.

The set orders the gates by risk. Each row names the dominant risk that remains when a task reaches the gate, the evidence that retires it, and the trade-off the gate's contributor manages.

| Gate | Dominant risk retired | Evidence | Trade-off |
|---|---|---|---|
| `undefined` | None: the gate records a need | The task's file | — |
| `defined` 📝 | Nobody agrees what the task delivers, why, or who answers for it | An authorised definition | Precision against premature commitment: enough to guide the mockup, no more |
| `mockup` 📌 | The task delivers the wrong outcome | A cheap model that provokes deliberation | Fidelity against cost and anchoring |
| `function` 🔧 | The chosen technology cannot achieve the function | A demonstration in that technology | Narrowness (fast feasibility evidence) against coverage (left to design) |
| `performance` ⚡, `reliability` ⚓ | The technology cannot reach a physical target | A prototype measurement | Measurement cost against design commitment |
| `design` 📐 | The solution does not hold across every environment, input and interface, or its parts do not compose | A model and its tests | Completeness against time; a gap surfaces later as rework |
| `implementation` 🧱 | The solution cannot be built as designed, completely and repeatably | Complete, pinned, buildable artefacts | When to define unit tests: with the code or before it |
| `unit` 📏 | A component misses its own specification | Passing unit tests in every configuration | Configuration breadth against equipment and time |
| `integrate` 🔗 | Components that work alone fail together | Passing system and integration tests | Integrating early and often against churn |
| `validate` 🌍 | The verified solution does not serve its users | Passing field evaluation | Field breadth against cost and delay |
| `release` 🚀 | The delivered solution cannot be identified, reproduced, supported or traced to its approval | Approved, documented, controlled variants | Control against speed |

The gates run from **what** (defined, mockup), through **whether it can work** (function, physical gates) and **how** (design, implementation), to **whether it does work**. Verification (`unit`, `integrate`) checks the solution against its specification; validation (`validate`) checks the specification against the need. `release` makes the result controllable.

```yaml
# gates.yaml — the software gate set
gates:
  - key: undefined
    symbol: ❔
    name: Undefined
    criteria: No one has started work on the definition
    risk: None; the gate records a need and retires no risk

  - key: defined
    symbol: 📝
    name: Defined
    criteria: Title, description, assignee and references define the outcome
    risk: Nobody agrees what the task delivers, why, or who answers for it
    conditions:
      - The title is a noun phrase that names the main artefact the task delivers or the property it achieves
      - The title is short enough to recognise at a glance and specific enough to tell the task apart from every other task in the project
      - The description states the outcome, its purpose and its scope, including what lies outside it, well enough that an informed domain expert can specify the mockup and the functional prototype
      - The assignee answers for all the task's work, doing it or delegating it through the task's junctions
      - The references cite every applicable historical precedent, requirement, design pattern and technical constraint
      - The junctions, the task's own or those it inherits, record each gate that does not apply and each gate the task hands to a subproject
      - The requirements name every task whose result this task needs
    guidance:
      - The description states the outcome, not the method; detail that belongs to the design binds the solution too early
      - A change to an authorised task by anyone but one of its authorities returns it to proposed (the Tableaux README.md, Proposed and authorised tasks), so a definition that has to change often was not ready
      - A task with no applicable reference carries none; the condition asks for every reference that applies, not for at least one

  - key: mockup
    symbol: 📌
    name: Mockup
    criteria: A mockup conveys the outcome and its essential trade-offs
    risk: The task delivers the wrong outcome, one its users or neighbouring tasks do not want
    conditions:
      - The mockup depicts each aspect of the outcome that its users or neighbouring tasks might not accept, among its appearance, its function as they would experience it, and its interfaces with their outcomes
      - The mockup puts the task's essential trade-offs before an informed analyst, in whatever medium conveys them most cheaply and quickly
      - Deliberation over the mockup settles, or explicitly defers, each trade-off it raises
      - The mockup claims nothing about feasibility; whatever technology it uses, it is no evidence for the functional prototype gate
    guidance:
      - The mockup omits the aspects nobody doubts; depicting them costs time and settles nothing
      - The mockup exists to provoke deliberation and explore the solution space cheaply; its value lies in the discussion, not in its fidelity
      - A person might use hand-drawn sketches, scale or toy physical models, or altered screenshots of incumbent solutions
      - An agent may use sophisticated media, or the eventual implementation technology, where that conveys the mockup's goals most expediently
      - 'The mockup is scaffolding; the project does not maintain it after the gate, and later decisions live in the design (Parnas and Clements, "A Rational Design Process: How and Why to Fake It", 1986)'
      - More fidelity answers more questions, but it costs time and anchors the discussion on one solution

  - key: function
    symbol: 🔧
    name: Functional prototype
    criteria: A technical demonstration of function exists
    risk: The chosen technology cannot achieve the required function
    conditions:
      - The demonstration uses the specific technology the task's eventual solution employs
      - The demonstration proves that this technology achieves each functional requirement the definition and the mockup settle
      - The demonstration runs on at least one representative execution environment or target
      - The tests prove the specified function and no more; they leave the full range of inputs, environments and failure modes to the design gate
      - The contributor records the technology choice and each unknown the demonstration leaves open, where the design's contributor finds them
    guidance:
      - A narrow prototype retires feasibility risk quickly and leaves coverage risk to the design; a broad one delays the evidence
      - The prototype may be discarded; the design need not grow from its code
      - A project that must prove physical properties follows this gate with the performance or reliability gate

  - key: design
    symbol: 📐
    name: Design
    criteria: A model and sufficient tests exist
    risk: The solution does not hold across every environment, input and interface, or its parts do not compose
    conditions:
      - The design defines every execution environment, target and peripheral hardware configuration the solution supports
      - The design models the composite system's function and performance well enough to implement from
      - The design enumerates the input combinations and failure modes the functional prototype deferred, and states the intended behaviour for each
      - The design defines every system and integration test of function and performance, each traceable to a requirement or to the model
      - The design defines the field evaluation criteria that the validation gate applies
      - The design identifies and references every externally sourced component
      - The design specifies, or references the specification of, every component interface completely
    guidance:
      - Sufficient means a reviewer can derive the implementation and its tests without making a further design decision
      - Completeness costs time before implementation; a gap left here surfaces as rework during integration, where it costs most

  - key: implementation
    symbol: 🧱
    name: Implementation
    criteria: Artefacts suffice for unit, integration and validation tests
    risk: The solution cannot be built as designed, completely and repeatably
    conditions:
      - Every locally developed component is complete; no placeholder stands in for designed function
      - Every externally sourced component is pinned to a version and referenced
      - The build produces the artefacts from version-controlled sources, and repeating it from the same sources produces equivalent artefacts
      - The contributor defines the unit tests for every locally developed component and the tests the project relies on for each externally sourced component
    guidance:
      - A departure from the design returns to the design gate rather than living only in the code
      - Unit tests defined here follow the code's structure; tests defined at the design gate would constrain that structure earlier

  - key: unit
    symbol: 📏
    name: Unit test
    criteria: All prescribed unit tests pass
    risk: A component does not meet its own specification
    conditions:
      - Every defined unit test passes in every execution environment, target and hardware configuration the design defines
      - Every defined unit test runs; the reviewer accepts each one skipped, disabled or waived
      - The tests run against the artefacts and pinned versions the implementation gate produced
    guidance:
      - A configuration left untested here moves its risk to integration

  - key: integrate
    symbol: 🔗
    name: Integration
    criteria: Assembled with neighbouring components
    risk: Components that work alone fail together, or the assembled system departs from the design's model
    conditions:
      - The assembly includes the neighbouring tasks' outcomes at the versions the project fixes
      - Every system and integration test of function and performance passes in every execution environment, target and hardware configuration the design defines
      - Measured performance agrees with the design's model, or the design records the difference
      - The field evaluation is ready; its conditions, use cases, sites and evaluators are arranged
    guidance:
      - Integrating early and often finds interaction faults cheaply but costs churn; integrating once finds them late

  - key: validate
    symbol: 🌍
    name: Validation
    criteria: Passes user and field tests
    risk: The verified solution does not serve its users' needs under real conditions
    conditions:
      - Every field evaluation criterion passes under its specified conditions and use cases
      - Representative users or operators, not only the contributors, carry out or witness the evaluation
      - The evaluated artefacts are the release candidate, identified by version
      - The contributor fixes and re-verifies each defect the evaluation finds, or the reviewer accepts it as a known issue
    guidance:
      - Verification asks whether the solution meets its specification; validation asks whether the specification meets the need
      - Each condition or use case left out of the field evaluation is a risk the release accepts

  - key: release
    symbol: 🚀
    name: Release
    criteria: All variants documented and approved
    risk: The delivered solution cannot be identified, reproduced, supported or traced to its approval
    conditions:
      - The documentation describes every released variant, and the junction's reviewer, or its contributor where it has none, approves each
      - The released artefacts are exactly the validated ones, identified by version and digest
      - The project documents every source repository and secures it against loss and unauthorised change
      - The project documents every build configuration and workflow and keeps them under version control, so that an authorised party can rebuild each variant
      - The release states its known issues, its limitations, the licences of its own and its externally sourced components, and how users report defects
    guidance:
      - Each approval step protects users and delays them; the project sets the controls the outcome's risk warrants

states:
  - { key: undefined, symbol: ⚪, severity: 0, synopsis: The work has not yet been defined }
  - { key: nominal,   symbol: 🟢, severity: 1, synopsis: The work is proceeding as expected }
  - { key: at_risk,   symbol: 🟡, severity: 2, synopsis: The work is at risk of stalling }
  - { key: stalled,   symbol: 🔴, severity: 3, synopsis: Practically all progress has stalled }
  - { key: complete,  symbol: ✅, severity: 0, synopsis: All deliverables satisfy their requirements }

reasons:
  - { key: overloaded, symbol: 🪫, synopsis: The assigned resource is overloaded }
  - { key: blocked,    symbol: ⛔, synopsis: An external resource is unavailable }
  - { key: review,     symbol: 👓, synopsis: The work waits for its reviewer }
```

### The physical gates

A project whose deliverable has physical properties to prove, such as a circuit's power budget, a structure's load or a component's service life, adds either or both of these gates after `function`. Each proves a target in a prototype before design commits to it. A software project leaves them out, and a task that needs neither sets `{ applies: false }` at the gate. A project that adds one copies its entry whole into `gates`, after the `function` entry of the software gate set.

```yaml
  - key: performance
    symbol: ⚡
    name: Performance prototype
    criteria: Target performance shown in the deliverable's technology
    risk: The deliverable's technology cannot reach the target performance
    conditions:
      - The task states each performance target as a quantity with its conditions
      - A prototype built in the deliverable's technology meets each target under those conditions
      - The contributor records the measured margin against each target
  - key: reliability
    symbol: ⚓
    name: Reliability prototype
    criteria: Target reliability shown in the fundamental technology
    risk: The fundamental technology cannot reach the target reliability
    conditions:
      - The task states each reliability target, such as a failure rate or a service life, with its conditions
      - Test, accelerated life test or analysis of the fundamental technology shows each target met
      - The contributor records the evidence and its confidence
```

## `agents.yaml`

The agents file lists the identities that are agents ([README.md](README.md#roles)). It is optional: without it, an identity is an agent's when a junction states it as contributor beside a `model`. A project that keeps it lists every agent there.

### Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
$id: tableaux/agents.schema.yaml
type: object
required: [agents]
additionalProperties: false
properties:
  agents:
    type: array
    minItems: 1
    uniqueItems: true
    items: { type: string, format: email }
```

### Fields

| Field    | Required | Meaning                                                                          |
|----------|----------|----------------------------------------------------------------------------------|
| `agents` | Yes      | The email addresses agents commit with, each once; every other identity in the project is a person's |

The file names identities and no models. One identity may run several models: the junction's `model` states the plan, and the `Model:` trailer records what ran ([Commit trailers](#commit-trailers)).

### Example

```yaml
# agents.yaml — the identities that are agents
agents:
  - noreply@anthropic.com      # every Claude model; the Model: trailer tells them apart
```

## `tasks/<id>.yaml`

A task file defines one task and its junctions. The file name carries the task's id; the file holds no `id` field.

An id is four lowercase hexadecimal digits chosen at random when the task is created. Wherever a file names an id, in `parent`, `requires` or `subproject`, it writes the id as a quoted string, because YAML reads an id such as `1000` as an integer and `1e10` as a float. A tool takes an id as the scalar's text as the file writes it, whatever YAML yields, so `0010` stays `0010` and `07e0` stays `07e0`, and it does so before it applies the schema below, whose `id` is a string. A validator then warns of an unquoted id, one the file writes in neither quotes, a block scalar nor `!!str`, whatever type YAML gives it.

### Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
$id: tableaux/task.schema.yaml
type: object
required: [title, description, assignee]
additionalProperties: false
$defs:
  id:
    type: string
    pattern: "^[0-9a-f]{4}$"
  key:
    type: string
    pattern: "^[a-z][a-z0-9_-]*$"
  email:
    type: string
    format: email
  url:
    type: string
    format: uri-reference
    minLength: 1
  commit:
    type: string
    pattern: "^[0-9a-f]{40}$"
  subproject:
    type: object
    required: [url]
    additionalProperties: false
    properties:
      url:    { $ref: "#/$defs/url" }
      id:     { $ref: "#/$defs/id" }
      commit: { $ref: "#/$defs/commit" }
  references:
    type: array
    items:
      type: object
      required: [url]
      additionalProperties: false
      properties:
        url:  { $ref: "#/$defs/url" }
        text: { type: string, minLength: 1 }
  junction:
    oneOf:
      - $ref: "#/$defs/plain"
      - $ref: "#/$defs/recursive"
      - $ref: "#/$defs/not_applicable"
  plain:
    type: object
    additionalProperties: false
    dependentRequired: { model: [contributor] }
    properties:
      contributor: { $ref: "#/$defs/email" }
      model:       { type: string, minLength: 1 }
      reviewer:    { oneOf: [{ $ref: "#/$defs/email" }, { const: false }] }
      references:  { $ref: "#/$defs/references" }
  recursive:
    type: object
    required: [subproject]
    additionalProperties: false
    properties:
      subproject: { $ref: "#/$defs/subproject" }
  not_applicable:
    type: object
    required: [applies]
    additionalProperties: false
    properties:
      applies: { const: false }
properties:
  title:       { type: string, minLength: 1 }
  description: { type: string, minLength: 1 }
  assignee:    { $ref: "#/$defs/email" }
  references:  { $ref: "#/$defs/references" }
  requires:
    type: array
    items:
      type: object
      oneOf:
        - required: [id]
        - required: [subproject]
      additionalProperties: false
      properties:
        id:   { $ref: "#/$defs/id" }
        subproject:
          allOf:
            - $ref: "#/$defs/subproject"
            - required: [id]
        from: { $ref: "#/$defs/key" }
        to:   { $ref: "#/$defs/key" }
        text: { type: string, minLength: 1 }
  subproject:  { $ref: "#/$defs/subproject" }
  junctions:
    type: object
    propertyNames:
      allOf:
        - $ref: "#/$defs/key"
        - not: { const: undefined }
    additionalProperties: { $ref: "#/$defs/junction" }
  parent:
    type: object
    required: [id]
    additionalProperties: false
    properties:
      id:    { $ref: "#/$defs/id" }
      order: { type: integer, minimum: 1 }
```

### Fields

| Field         | Required | Meaning                                                                          |
|---------------|----------|----------------------------------------------------------------------------------|
| `title`       | Yes      | A brief synopsis of the activity or deliverable                                  |
| `description` | Yes      | The task's outcome and scope, in prose                                           |
| `assignee`    | Yes      | The email address of the person or agent responsible, as it appears in its Git commits |
| `references`  | No       | Links that expand the task                                                       |
| `requires`    | No       | Tasks whose results this task needs                                              |
| `subproject`  | No       | The project that does the task's work at every gate after its definition, in the form below; an entry under `junctions` replaces it at its gate ([README.md](README.md#junctions)) |
| `junctions`   | No       | Per-gate detail, keyed by gate key other than `undefined`; a gate absent here takes the plain default |
| `parent`      | No       | The task's place in the tree; absent only on the root task                       |

`references[]`

| Field  | Required | Meaning                                                                          |
|--------|----------|----------------------------------------------------------------------------------|
| `url`  | Yes      | An absolute URL, or a path relative to the repository root                       |
| `text` | No       | The text a view displays for the link; defaults to `url`                         |

`requires[]`

| Field        | Required               | Meaning                                                                          |
|--------------|------------------------|----------------------------------------------------------------------------------|
| `id`         | One of `id`, `subproject` | The id of the originating task, whose result this task needs, in this project |
| `subproject` | One of `id`, `subproject` | The originating task in another Tableaux project, in the form below with `id` required, since a requirement names one task's result |
| `from`       | No                     | The originating gate: the gate the originating task must have completed, in its own project's `gates.yaml`; defaults to its last applicable gate |
| `to`         | No                     | The terminating gate: the gate of this task whose work needs the result; defaults to its first applicable gate after `undefined` |
| `text`       | No                     | A summary of what passes from the originating task to this one                   |

`junctions.<gate>` is one of three kinds, told apart by its fields.

| Kind           | Field         | Required | Meaning                                                                    |
|----------------|---------------|----------|----------------------------------------------------------------------------|
| Plain          | `contributor` | No       | The email address of who does the work at this gate; defaults to `assignee` |
|                | `model`       | No       | The model the contributor should run, when the contributor is an agent: an identifier or a prefix of one; stated together with `contributor`, never alone, since a model names no one |
|                | `reviewer`    | No       | The email address of whoever accepts the work at this gate, or `false`, which waives review; at an agent's junction it defaults to the nearest person among the assignee and the authorities ([README.md](README.md#junctions)) |
|                | `references`  | No       | Links that expand the gate's criteria for this task; same form as the task's |
| Recursive      | `subproject`  | Yes      | The project that does the work and the task there, in the form below; `id` defaults to that project's root |
| Not applicable | `applies`     | Yes      | Always `false`; the entry's presence exempts the gate, and `true` would restate the default the file omits |

`subproject`, on a task, a recursive junction or a cross-project requirement. Its `url` fixes the commit the other project is read at ([README.md](README.md#junctions)), or, on a requirement that states no `commit`, the trunk whose tip it is read at ([README.md](README.md#tasks)).

| Field    | Required            | Meaning                                                                          |
|----------|---------------------|----------------------------------------------------------------------------------|
| `url`    | Yes                 | The other project's repository: a path relative to this repository's root, which is a submodule read at its pin or a directory of this repository read at the same commit, or an absolute URL |
| `id`     | On a requirement    | The task in that project; on a task or a junction, defaults to that project's root |
| `commit` | On an absolute URL of a task or a junction | The full hash of the commit the project is read at; a requirement on an absolute URL may leave it out until the commit exists, and is then read at its trunk's tip; on a submodule path it restates the pin and must equal it; on a same-repository path it is an error |

`parent`

| Field   | Required | Meaning                                                                          |
|---------|----------|----------------------------------------------------------------------------------|
| `id`    | Yes      | The id of the parent task                                                        |
| `order` | No       | The task's rank among its siblings, a strictly positive integer; lower sorts first |

### Examples

The examples plan a weather station, whose circuit board has physical targets, so its `gates.yaml` adds both physical gates.

```yaml
# tasks/a1c0.yaml — the root task
title: Weather station
description: >
  A solar-powered sensor node, a gateway that stores its readings,
  and a dashboard, mounted on a mast at the allotment.
assignee: ada@example.org
references:
  - { url: docs/overview.md, text: Project overview }
```

```yaml
# tasks/9f31.yaml — a leaf task
title: Sensor board
description: >
  The PCB that carries the barometer, hygrometer and thermometer
  and powers them from the solar cell within the power budget.
assignee: ada@example.org
references:
  - { url: docs/sensor-board.md }
  - { url: https://example.org/datasheets/bmp390.pdf, text: Barometer datasheet }
junctions:
  performance: { references: [{ url: docs/sensor-board.md#power-budget, text: Power budget }] }
  validate:    { reviewer: ben@example.org }
parent: { id: "4e2b", order: 1 }
```

```yaml
# tasks/c07d.yaml — a leaf task that requires another and shows every junction kind
title: Node firmware
description: Reads the sensors, sleeps between readings and publishes to the gateway.
assignee: ben@example.org
requires:
  - { id: "9f31", from: design, to: implementation, text: Pin map and sensor bus }
junctions:
  reliability:    { applies: false }
  implementation: { subproject: { url: firmware, id: "f1a0" } }   # a submodule path, read at the commit it pins
  unit:           { contributor: opus@example.org, model: claude-opus-5-5 }
parent: { id: "4e2b", order: 2 }
```

```yaml
# tasks/5e6f.yaml — a leaf that hands every gate after defined to one subproject
title: Gateway software
description: The receiver and the database service, planned and built in their own repository.
assignee: ada@example.org
subproject: { url: gateway }                  # a submodule path: a recursive junction at every gate after defined
junctions:
  release: { reviewer: ben@example.org }      # the task's own entry replaces the field at its gate
parent: { id: "a1c0", order: 4 }
```

```yaml
# firmware/.tableaux/tasks/f1a0.yaml — the subproject's task, which requires tasks in two other projects
title: Weather node image
description: >
  The image for the sensor node: a sensor read loop, a sleep scheduler
  and a LoRa publisher.
assignee: ben@example.org
requires:
  # a shared library the firmware does not vendor, read at the commit named; advancing it is the pin change
  - { subproject: { url: https://example.org/lora-lib.git, id: "d2a7", commit: 4c1f7e9b2a6d0f3e8b5c9a1d7e2f4b6c8d0a3e5f },
      from: release, to: implementation, text: The LoRa driver }
  # the parent project, upward: a subproject cannot pin its parent, so it names the parent by URL and commit
  - { subproject: { url: https://example.org/weather-station.git, id: "9f31", commit: 9b3e2d1c0a7f6e5d4c3b2a1908f7e6d5c4b3a291 },
      from: design, to: design, text: Pin map and sensor bus }
  # a sibling's work that no commit shows yet: unpinned, read at that project's trunk tip until a commit is stated
  - { subproject: { url: https://example.org/gateway.git, id: "e2c4" }, from: implementation, to: integrate, text: The receiver's frame format }
parent: { id: "b7d2", order: 1 }
```

## `status/<id>.yaml`

A status file records the current status of one leaf task. The file name carries the task's id.

### Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
$id: tableaux/status.schema.yaml
type: object
required: [gate]
additionalProperties: false
$defs:
  key:
    type: string
    pattern: "^[a-z][a-z0-9_-]*$"
properties:
  gate:   { $ref: "#/$defs/key" }
  state:  { $ref: "#/$defs/key" }
  reason: { $ref: "#/$defs/key" }
  note:   { type: string, minLength: 1 }
allOf:
  - if:   { properties: { gate: { const: undefined } } }
    then: { required: [state], properties: { state: { const: undefined } } }
  - if:   { required: [state], properties: { state: { const: undefined } } }
    then: { properties: { gate: { const: undefined } } }
```

### Fields

| Field    | Required | Meaning                                                                          |
|----------|----------|----------------------------------------------------------------------------------|
| `gate`   | Yes      | The key of the last gate the task has completed; `undefined` when none           |
| `state`  | No       | The key of the task's state towards its next gate; absent only when the next junction is recursive |
| `reason` | No       | The key of a reason from `gates.yaml` that explains the state                    |
| `note`   | No       | A brief remark on the status                                                     |

The file holds no date and no recorder: Git supplies both (see [README.md](README.md#status)).

### Examples

```yaml
# status/9f31.yaml
gate: function
state: stalled
reason: blocked
note: Barometer ICs on 14-week backorder
```

```yaml
# status/c07d.yaml — the next junction, implementation, is recursive
gate: design
```

## History

A history is the sequence of events that Git records for one task, or for the whole project, in author-time order. A tool derives it from the log and emits it in the form below; nothing stores it. A task with a recursive junction takes in the subproject task's events up to the commit its linkage fixes, inline in the same order, after the project's own events of one author time, each marked by `subproject` ([README.md](README.md#history)).

### Schema

```yaml
$schema: https://json-schema.org/draft/2020-12/schema
$id: tableaux/history.schema.yaml
type: array
items:
  type: object
  required: [date, commit, by, task, event]
  additionalProperties: false
  properties:
    date:   { type: string, format: date }
    commit: { type: string, pattern: "^[0-9a-f]{7,40}$" }
    by:     { type: string, format: email }
    task:   { type: string, pattern: "^[0-9a-f]{4}$" }
    event:  { enum: [task, authorised, status, reaffirmed, reviewed, pin] }
    gate:   { type: string, pattern: "^[a-z][a-z0-9_-]*$" }
    state:  { type: string, pattern: "^[a-z][a-z0-9_-]*$" }
    reason: { type: string, pattern: "^[a-z][a-z0-9_-]*$" }
    note:   { type: string, minLength: 1 }
    url:    { type: string, minLength: 1 }
    old:    { type: string, pattern: "^[0-9a-f]{7,40}$" }
    new:    { type: string, pattern: "^[0-9a-f]{7,40}$" }
    subproject: { type: string, pattern: "^[0-9a-f]{4}$" }
```

### Fields

| Field    | Required | Meaning                                                                          |
|----------|----------|----------------------------------------------------------------------------------|
| `date`   | Yes      | The commit's author date                                                         |
| `commit` | Yes      | The commit's abbreviated or full hash                                            |
| `by`     | Yes      | The commit's author email address                                                |
| `task`   | Yes      | The task the event concerns, as a quoted string                                  |
| `event`  | Yes      | What the commit did to the task (see the table below)                            |
| `gate`   | No       | For `status`, the gate recorded; for `reviewed`, the gate accepted               |
| `state`, `reason`, `note` | No | For `status`, the values recorded                                        |
| `url`    | For `pin` | The `url` of the junction or requirement whose commit moved                     |
| `old`, `new` | For `pin` | The commit the linkage read before and reads now; `old` is absent when the linkage first appears or first states a `commit` |
| `subproject` | No     | For an event taken from a subproject's task, that task's id, as a quoted string; `task` names the task here whose linkage reads it |

| Event        | Source in the commit                                     |
|--------------|----------------------------------------------------------|
| `task`       | A change to `tasks/<id>.yaml`                            |
| `authorised` | An `Authorised: <id>` trailer, or a merge on the trunk's first-parent line that changes `tasks/<id>.yaml` against its first parent ([README.md](README.md#history)) |
| `status`     | A change to `status/<id>.yaml`                           |
| `reaffirmed` | A `Reaffirmed: <id>` trailer                             |
| `reviewed`   | A `Reviewed: <id> <gate>` trailer                        |
| `pin`        | A change to the commit a linkage reads: a submodule pin moved at the path a junction, a requirement or the `subproject` field of the task names, or a `commit` field changed or first stated in `tasks/<id>.yaml`, which is a `task` event too |

### Example

The example shows a review that follows the status it accepts, Ada's `mockup` of 09-22 and Ben's review of 09-24, so the status is valid from the review on; the order [README.md](README.md#status) gives keeps every commit valid.

```yaml
- { date: 2026-09-17, commit: 2d6b0f4, by: ben@example.org, task: "c07d", event: status, subproject: "f1a0", gate: design, state: nominal, note: Sleep scheduler in progress }
- { date: 2026-09-18, commit: 3e1f0a2, by: ada@example.org, task: "9f31", event: task }
- { date: 2026-09-19, commit: 8c44b7d, by: ben@example.org, task: "9f31", event: authorised }
- { date: 2026-09-22, commit: b02e9c1, by: ada@example.org, task: "9f31", event: status, gate: mockup, state: nominal }
- { date: 2026-09-24, commit: 5d7a3f8, by: ben@example.org, task: "9f31", event: reviewed, gate: mockup }
- { date: 2026-09-25, commit: e91c604, by: ada@example.org, task: "9f31", event: status, gate: function, state: stalled, reason: blocked, note: Barometer ICs on 14-week backorder }
- { date: 2026-09-26, commit: 4a9d1e7, by: ben@example.org, task: "c07d", event: status, gate: design }
- { date: 2026-09-26, commit: 4a9d1e7, by: ben@example.org, task: "c07d", event: pin, url: firmware, new: c3b7e12 }
- { date: 2026-09-28, commit: 71bd2e5, by: ada@example.org, task: "9f31", event: reaffirmed }
```

## Commit trailers

A commit message may carry the trailers below, one task per line, among its other trailers. A task trailer names a task in the project and, for `Reviewed:`, a gate in `gates.yaml` that applies to that task; a validator warns of a trailer that names neither, since Git keeps it and the method cannot read it. `Model:` and `Co-Authored-By:` name no task. `Model:` records the model that ran, on every commit an agent makes and on a commit a person makes with an agent's help. `Co-Authored-By:`, Git's convention, names on a person's commit the agent that helped; the method reads it only where its email is an agent's ([README.md](README.md#roles)), and a tool reads the two together to see agent work whoever the author is.

| Trailer                  | Meaning                                                              |
|--------------------------|----------------------------------------------------------------------|
| `Authorised: <id>`       | The committer, as one of the task's authorities, accepts it as it stands |
| `Reviewed: <id> <gate>`  | The committer accepts the task's work at the gate                    |
| `Reaffirmed: <id>`       | The committer confirms the task's status as it stands, on this date  |
| `Model: <identifier>`    | The model that made this commit, or helped its author make it, as the harness reports it; it names no task |
| `Co-Authored-By: <name> <email>` | An agent that helped the author make this commit, read where the email is an agent's; it names no task |

Examples: an authority accepts two tasks and a design, and `opus@example.org`, the agent at the node firmware's `unit` junction, records that gate under its own identity, with no `Reviewed:` line, since Ben, its reviewer, accepts the work in a commit of his own:

```
Accept the sensor board and node firmware tasks

Authorised: 9f31
Authorised: c07d
Reviewed: 9f31 design
```

```
Record the node firmware at its unit gate

Model: claude-opus-5-5
Co-Authored-By: Opus <opus@example.org>
```
