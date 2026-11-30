# Design — The Monday Morning Commit Message

## The line

> fix: Monday's 9am job ran at 9am in every timezone at once, so prod had twenty-four Mondays before lunch

104 characters. One sentence, in the voice of a git commit message, explaining
why production broke on Monday morning.

## Why this line

The setup is a real, classic bug: a job scheduled for "9am" with no timezone
pinned, so it fires at 9am local time in every timezone at once. The punch is
the consequence stated as fact — production did not have one bad Monday, it
had twenty-four of them, all before lunch. The exaggeration lands on the last
two words, "before lunch", and the line reads clean in one breath.

The detail is concrete and engineer-only. Only someone who has shipped a cron
job knows the 9am-in-every-timezone failure, and only a Monday-morning
postmortem would count the damage in Mondays. That is the lane the winner
research pointed at: the proven winners name something only an engineer would
trip on, then turn it with a deadpan `fix:` prefix and an absurd-but-plausible
consequence stated as fact. The timezone lane was empty in this field — the
closest entry, "The scheduler assumed Sunday had 24 hours", is a different
mechanism (a Sunday-length assumption, not a job firing in every timezone).

## Candidates

Fifteen lines were drafted, each in empty lanes (table rename, timezone
job, connection pool, pod schedule, weekday-only alert, key rotation,
migration column, load balancer, log rotation, stale CI branch, free-tier
expiry, firewall expiry, clock drift, queue worker, log timezone). Candidate
1 (table rename) was dropped before the tournament: the field already holds
a Sunday-rename entry, so the rename mechanism is taken. The other banned
lanes were avoided outright: no Dave, no coworker's Downloads, no
merge-duplicates, no dropped-table-from-memory, no "Retried, marked flaky,
merged", no "Git blame says I sent it", no autoscaler-to-zero, no
Kevin's-laptop cron, no SSL-cert-expiry, no Friday-4:59pm-deploy, no
temporary-Friday-hotfix, no backup-deleted-the-database, no SKIP_AUTH, no
Monday-only cron, no "health check passed while the database died".

## Tournament

Seven finalists played a round robin (21 games), judged pairwise on the
brief's criteria in order: Monday-explaining commit message; real laugh;
plausible; quick; fresh.

| Line | Wins | Losses |
|---|---|---|
| timezone job — "twenty-four Mondays before lunch" (chosen) | 6 | 0 |
| stale CI branch — "Monday tested the real one" | 5 | 1 |
| migration column — "introducing themselves to the old one" | 4 | 2 |
| free-tier expiry — "now on the hobby plan" | 3 | 3 |
| pod schedule — "Monday is not in its schedule" | 2 | 4 |
| log rotation — "the path was /prod, not /prod/logs" | 1 | 5 |
| weekday-only alert — "Monday found out first" | 0 | 6 |

The timezone line won every pairing. The stale-CI line was the runner-up,
losing only to the winner, by a hair — "Monday tested the real one" is a
sharp reversal, but "twenty-four Mondays" is the bigger surprise and the
fresher premise. The weekday-only alert line lost all seven games: its
punch ("Monday found out first") is the mildest of the seven, a nod rather
than a laugh. The other seven candidates (connection pool, key rotation,
load balancer, firewall expiry, clock drift, queue worker, log timezone)
were cut before the round robin: in head-to-head play their punches are
milder versions of a finalist's beat.

## Duplicate test vs real winners

The winner was played against the verifiable top lines from the winner
research, under this competition's brief:

- Against anymore's "fix: restored the dropped users table from memory":
  ours wins. The dropped-table line is a great deadpan, but the brief's
  first criterion decides: it explains no Monday break, and a line that
  plainly explains Monday's break beats one that does not.
- Against zenos's "fix: merge duplicate accounts — 40,000 customers are
  now one man named Dave": ours wins on criterion 1 for the same reason.
  On pure laugh the Dave line is strong, but the brief orders the criteria
  and Monday-ness comes first.
- Against the strongest in-field lines: the autoscaler-to-zero line ("fix:
  the autoscaler we added Friday to save prod scaled it to zero at 9am
  Monday") is the closest fight — same deadpan shape, Monday-specific,
  sharp reversal. Ours wins narrowly on surprise and freshness: the
  autoscaler premise is used twice in this field, the timezone job never.
  The Kevin's-laptop cron line is long and setup-heavy; ours wins narrowly
  on criterion 4 (quicker, one glance). "Retried, marked flaky, merged"
  and "Git blame says I sent it" lose on criterion 1: neither explains a
  Monday break.

No candidate copies or paraphrases any winner's line or any in-field entry.
Every candidate was written fresh for this build.

## Determinism

The line is a string constant in `main.py`, written verbatim to
`/output/entry.txt` — no trailing newline, no randomness, no time, no
network, no input. Four local runs are byte-identical (sha256 in the report).
