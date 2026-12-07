#!/bin/sh
# gate-conditions-raised : olive plans the project at language 0.4.0, where each gate states its
# criteria alone. pat records b2c9 at design under those gates. olive then raises the language to
# 0.5.0 and gives the design gate a risk, conditions and guidance in one commit. The branch
# before stops at C2, so a tool that reads it reads that commit's gates.yaml.
. "$LIB"

init
plan
put .tableaux/version.yaml <<'V'
tableaux: 0.4.0
trunk: main
V
cp "$(dirname "$LIB")/base/.tableaux/gates.yaml" "$REPO/.tableaux/gates.yaml"
put .tableaux/status/b2c9.yaml <<'S'
gate: defined
state: nominal
S
who olive; on 2026-09-01
commit C1 'Plan the project'

who pat; on 2026-09-02
cp "$ENTRY/project/.tableaux/status/b2c9.yaml" "$REPO/.tableaux/status/"
commit C2 'Record the leaf at design'
branch before                                    # the trunk as it stood before the raise
checkout main

who olive; on 2026-09-03
cp "$ENTRY/project/.tableaux/version.yaml" "$ENTRY/project/.tableaux/gates.yaml" "$REPO/.tableaux/"
commit C3 'Raise the language and state the design conditions'
