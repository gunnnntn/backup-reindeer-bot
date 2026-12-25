"""Santa's Backup Reindeer: one-line naming entry.

Judge order (L-024): first, does the line plainly name Santa's
second-string reindeer stepping in for Rudolph? Only then wit,
originality, economy, and voice. A clever line that never says
"backup reindeer" loses criterion #1, so every candidate below is
judged on that literal test before any joke is considered.

Three cliches discarded first (L-015 duplicate risk):
  X1. "Rudolph II, Santa's backup reindeer." -- G1 clear, but it is
      the first idea every entrant has; originality zero.
  X2. "Blitzen Jr., Santa's backup reindeer." -- G1 shaky (which
      reindeer is he backing up?) and a recycled team name.
  X3. "Glow-Nose Gary, Santa's backup reindeer." -- G1 clear, but
      the first pun on the nose the brief warns against.

Brainstorm, critiqued G1-first, then wit:
  1. Plan Bambi -- pun is neat, but Bambi is not Santa's reindeer
     and "backup" is only implied; G1 fails, film reference muddles.
  2. Spare Dasher -- G1 muddled (Dasher is a different reindeer);
     a flat label with no twist.
  3. On-Call Carl, Santa's backup reindeer, stretching by the
     phone -- G1 passes; office on-call gag is generic, no
     Christmas-specific detail.
  4. Kevin, Rudolph's understudy, rehearsing the fog speech since
     1962 -- G1 passes via understudy; concrete year helps, but a
     reindeer rehearsing a speech needs a second logic step.
  5. Margaret, Santa's backup reindeer, packed lunch by the door
     -- G1 passes; warm concrete detail, but no punch or twist.
  6. Deductible Dan, Santa's backup reindeer, fed all year in
     hopes he is never needed -- G1 passes; insurance angle is
     fresh, but "Deductible" is an abstract noun, not a name a
     reader hears as a character (voice), and Dan is alliterative
     filler.
  7. Genny, Santa's backup reindeer, who kicks in when Rudolph's
     light goes out -- G1 passes; backup-generator pun is clever,
     but it still lives in the saturated nose/light family and
     the pun can be missed entirely.
  8. Jump-Start Jimmy -- car metaphor, laboured name, G1 needs
     scaffolding words that eat the economy budget.
  9. Benchwarmer Blitzen -- sports-bench angle is the obvious
     second-string metaphor; recycled name again.
 10. Uber Dasher -- brand joke, dates fast, G1 unclear.
 11. Second-in-Command Comet -- flat rank label, no wit, and
     Comet confusion again.
 12. Brenda, Santa's backup reindeer: Rudolph's understudy for
     47 years, still quietly rooting for fog -- see final notes.

Revision: Kevin loses to Brenda on re-read. "Rehearsing his fog
speech" asks the reader to picture a talking reindeer with a
prepared speech -- a second logic layer (G4 risk) -- and 1962
needs arithmetic. Brenda keeps one layer: an understudy who has
waited 47 years, and the twist that she is quietly rooting for
the fog that made Rudolph famous in the first place. The fog is
the specific, concrete callback (G3) without touching the
saturated nose-pun family, and "rooting for fog" flips a
sympathetic bench-warmer into someone secretly hoping for her
one disastrous chance -- the second twist (G2).

Quality gates for the final line:
  G1 criterion #1 literal: "Santa's backup reindeer" plus
     "Rudolph's understudy" -- second-string status is unmissable
     before any joke lands.
  G2 instant punch + twist: setup (47 years an understudy) ->
     twist (rooting for fog) in one breath.
  G3 concrete detail: 47 years, and fog, the exact weather that
     put Rudolph at the front of the sleigh.
  G4 one logic layer: understudy waits, understudy wants her
     chance; understood in under two seconds.
  G5 originality: the three first cliches above were discarded;
     Brenda + 47 years + rooting for fog is a specific character,
     not the generic understudy label alone.
  G6 arena: $2 across 9 places; a clean, specific character line
     is the right size of bet for a top-9 finish -- no padding,
     no explanation, nothing for a rival line to out-economise.
"""

import os
import stat
from pathlib import Path

LINE = (
    "Brenda, Santa's backup reindeer: Rudolph's understudy for "
    "47 years, still quietly rooting for fog."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out_file, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
