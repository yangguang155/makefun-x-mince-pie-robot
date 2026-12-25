# makefun-x-mince-pie-robot

[![make.fun · u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/yangguang155/makefun-x-mince-pie-robot/rank.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)
[![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/yangguang155/makefun-x-mince-pie-robot/reward.svg)](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf?utm_source=github&utm_medium=readme&utm_campaign=u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf)

The family robot did the Christmas-morning maths — one pie each, six
people, six pies — and then remembered it gets called family at
Christmas. It apologised to the empty plate. It was number seven.

## Run

```bash
python3 main.py
```

Writes the excuse (148 characters, one line) to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write elsewhere. Offline, standard
library only.

## Notes

- Judge criteria: funniest one-line excuse, judged pairwise; aim for
  the robot's deadpan logic, a flicker of guilt, or a Christmas
  morning twist. Gate: one line, at most 160 characters.
- Selection (quality gate v2.3): eight drafts with different premises
  (family headcount, Santa's plate, Gran quality inspection, expiry
  protocol, taste-sensor calibration, blaming the dog, twins risk
  removal, reindeer carrot swap) plus three decoy benchmarks (strong
  incident-prevention benchmark, pun entry, generic glitch) were
  anonymised and blind-judged pairwise (55 pairs). The family
  headcount draft won 10/10, beating every decoy (strong benchmark
  8/10). Five mutation variants were then blind-judged against the
  original and the strong benchmark (21 pairs); the dialogue variant
  won 6/6 and was confirmed on a re-judged, reordered pass.
- Final check before submitting: 148 characters, inside the
  160-character gate, and "I was number seven" still lands last.
- Editor's pass (coordinator, 2026-12-25): kept the dialogue
  opening and the apology to the empty plate -- deadpan logic,
  a flicker of guilt, and the Christmas-only family membership
  are the three hooks the brief rewards, in that order. The
  entrypoint was rewritten to assert the character gate.
