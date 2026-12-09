# Global tableau

**How does the whole project stand?** Tableaux tooling · ref `main` · window 1 · level glance

Legend: `tabloio gates`.

| Id | Task | ❔…📐 ×22 | 🧱 | 📏 | 🔗 | 🌍 | 🚀 |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|
| [`437e`](.tableaux/tasks/437e.yaml) | **Tableaux tooling** |  | 🟢 | 🤖 | 🤖 | 🤖👀 | 🧑 |
| [`bc63`](.tableaux/tasks/bc63.yaml) | &nbsp;&nbsp;**Method** (32) |  | 🟢 | 🤖 | 🤖 | 🤖👀 | 🧑 |
| [`77b2`](.tableaux/tasks/77b2.yaml) | &nbsp;&nbsp;tablo: backend library and plumbing |  |  |  |  | 🟢 | 🪆 |
| [`6103`](.tableaux/tasks/6103.yaml) | &nbsp;&nbsp;tabloio: command line, output and input |  |  |  |  | 🟢 | 🪆 |
| [`c6e8`](.tableaux/tasks/c6e8.yaml) | &nbsp;&nbsp;tablotui: terminal user interface |  |  |  |  | 🟢 | 🪆 |
| [`595e`](.tableaux/tasks/595e.yaml) | &nbsp;&nbsp;tableaud: local daemon and HTML |  |  |  |  | 🟢 | 🪆 |

❔ undefined · 📐 design · 🧱 implementation · 📏 unit · 🔗 integrate · 🌍 validate · 🚀 release · 🟢 nominal · 🧑 a person contributes · 🤖 an agent contributes · 👀 a reviewer accepts · 🪆 a subproject does the work.

## Notes

| Rows | Date | Note | From |
|---|---|---|---|
| `437e` | 2026-09-30 | The Roles text is on the trunk and covers all seven roles; the validate gate awaits the owner | rolled up from `bc63` Method |
| `bc63` | 2026-09-30 | The Roles text is on the trunk and covers all seven roles; the validate gate awaits the owner | rolled up from `c2ad` Roles |
| `77b2` | 2026-10-26 | Each front end builds and passes on tablo at 0.5.0 by its main (tabloio 77d3972, tablotui 853f16d, tableaud b6d305e), save tabloio's two 5fe3 provenance goldens, which predate tablo v0.2.1 and which 5b01's implementation regenerates by the owner's ruling of 2026-12-08; the front-end designs move the skipped-key lists in T5, tableaud's internal/web/testdata/skipped-fields.txt in 4a42 and tablotui's internal/source/testdata/skipped-keys.txt in 04c3 once it reads a project at 0.5.0, while whether tabloio's internal/cli/testdata/t17-skipped-keys.txt moves is 5b01's to decide; validate needs the owner reading a project at 0.5.0 through the released tools, at plan T9. | `b2c1` tablo in `subprojects/tablo` at `2a36865`, at 🔗 integrate |
| `6103` | 2026-10-23 | The task assembles with tablo 973fb73 as the pin, tableaud 27ae5e2 at its tabloio pin ed93f69 and at this tip, and tablotui b7cf0d1 with tabloio replaced; validate needs the owner's reading of the brief and the detail views of a project at 0.5.0 through the released tools at plan T9 | `07e0` tabloio in `subprojects/tabloio` at `d6e9b13`, at 🔗 integrate |
| `c6e8` | 2026-10-28 | The queue pane assembles with tablo 973fb73 and CI's corpus at 92d8eee (T5 to T7 pass, 248 keys), builds and tests unchanged against tabloio 099d07c, and matches the labels of tabloio 099d07c and tableaud 27ae5e2; validate needs the owner reading the queue pane in the terminals of daily use at plan T9 | `40e8` tablotui in `subprojects/tablotui` at `22c67f5`, at 🔗 integrate |
| `595e` | 2026-10-28 | The pages assemble with tablo at 973fb73 and tabloio at ed93f69 and read tabloio 099d07c and tablotui b7cf0d1 with matching labels; validate needs the owner reading the gate page and the queue in a browser and a screen reader at plan T9 for V1 to V3 | `8608` tableaud in `subprojects/tableaud` at `0257f26`, at 🔗 integrate |

Command: `tabloio tableau --ref main --window 1 --level glance`
