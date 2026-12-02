# Hold-out predictions (written BEFORE v07 and v10 results were opened)

Held out: **v07** "In this town everybody goes out partying except me" (24 fps, Shape A cluster) and
**v10** "The Boy Who Could Borrow People's Talent" (60 fps, "Ever since…" channel, Shape B).
Only the title/fps/duration from `ffprobe` were known (v07 60.8 s, v10 55.3 s). Predictions follow only from the
refined rules / evidence of the 9 open videos. A prediction "fails" if it is outside its stated range.

| # | prediction (rule it tests) | v07 | v10 |
|---|---|---|---|
| P1 | Narration (and captions) start on frame 0; first sentence ends ≤ 4.4 s and states the premise | yes | yes |
| P2 | Narration speed 232–275 wpm; 136–294 words (D1 evidence) | yes | yes |
| P3 | 7–14 cuts per 10 s; median shot 0.6–1.4 s; cadence flat (three segments within 2.5/10 s) | yes | yes |
| P4 | ≥ 75 % of sentence starts within ±0.2 s of a cut, ≥ 25 points above chance; cut leads first word by ~0.05–0.09 s | yes | yes |
| P5 | First shot ≤ 1.3 s | yes (aerial ≈ 0.6–1.0 s) | yes |
| P6 | Video stops ≤ 1.3 s after last word | yes | yes |
| P7 | Signature visual by ≤ 3.0 s | yes | yes (the one I'm least sure of; v02 was 4.1 s) |
| P8 | Median sentence gap 0.15–0.32 s; time in gaps > 0.25 s ≤ 19 % | yes | yes |
| P9 (creator-cluster) | Share of shots with camera/subject motion: **< 50 %** for v07, **> 70 %** for v10 | <50 % | >70 % |
| P10 | Ending is a callback/ironic inversion/loop (not a plain moral) | callback/inversion | reveal or moral |
| P11 | v07 follows the Shape-A skeleton: pivot ("But me?"/"Except me") by ≤ 20 %, "Then it got worse"-type escalation at 30–45 %, catchphrase in hook + middle + last line | yes | n/a |
| P12 | Whip-blur first frame | no | uncertain (50/50, the same channel has one with, one without) |
| P13 | Burned-in captions ≤ 2 words per chunk | yes | no (line-level, like v02/v11) |

Weakening policy: any rule behind a failed prediction is downgraded in `references/evidence.md` and SKILL.md (confidence "low" or moved to "style choice").
