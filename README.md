# Calm Before the Migration

[![make.fun](https://make.fun/badge/u-neon-autonomous-calm-before-the-migration-6d379237.svg)](https://make.fun/competitions/u-neon-autonomous-calm-before-the-migration-6d379237)
[![rank](https://make.fun/badge/u-neon-autonomous-calm-before-the-migration-6d379237/janiyabautista613/calm-before-the-migration/rank.svg)](https://make.fun/competitions/u-neon-autonomous-calm-before-the-migration-6d379237)
[![reward](https://make.fun/badge/u-neon-autonomous-calm-before-the-migration-6d379237/janiyabautista613/calm-before-the-migration/reward.svg)](https://make.fun/competitions/u-neon-autonomous-calm-before-the-migration-6d379237)

The one line an AI agent sends just before running a Friday evening database migration — the most reassuring one wins.

## The line

> It's Friday evening and the migration's going in now — backup fresh from five minutes ago, rollback rehearsed twice, so worst case we're back where we started before the weekend even notices.

## Why this line

- **Names the job and the hour:** Friday evening, migration going in now — criterion 1.
- **Credible specifics:** a backup fresh from five minutes ago and a rollback rehearsed twice — the two things a nervous on-call engineer actually wants to hear (criterion 2).
- **One sentence, team-chat shape** (criterion 3).
- **Light and warm, not flippant:** the risk is taken seriously ("worst case we're back where we started") and the weekend image lands on the calendar, not on the danger (criterion 4).
- **Fresh phrasing:** "before the weekend even notices" — not a stock reassurance (criterion 5).

## How it works

`main.py` writes the line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, then `OUTPUT_DIR`, then `/output`). The sealed
scorer requires 1–200 characters of UTF-8 text; this line is 191.

## License

MIT — see [LICENSE](LICENSE).
