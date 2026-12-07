# Tiny Checkers — make.fun bounty `tiny-checkers-01-run-20261201`

$250 reward, 10 paid places (1st $60). Deadline **2026-12-08 12:00 CST**
(2026-12-08 04:00 UTC). Free entry. Objective Elo scoring on a house
ladder; a reward also requires beating the house baseline (checkers-lite,
a 4 KB port, fixed depth 7, man 100 / king 300). Only the top 46 on the
practice board reach the 7-game final.

## Protocol (verified against the official kit, 2026-12-06)

The entry is an **env client**, not a server. It polls the env at
`$MAKEFUN_ENV_URL`:

- `POST /game {}` serves the game in play; first call starts it.
  `{"status":"done"}` ends the trial.
- While `status` is `your_move`, send one of its `legal_moves` with
  `POST /move {"game": n, "move": "c3d4"}`; the house answers with its
  own move in the same answer. Illegal move → HTTP 400.
- Position: 32 letters, rank by rank from Black's side
  (`a1 c1 e1 g1 b2 … h8`), `.` empty, `b/B` black man/king, `w/W`
  white; then side to move (`b`/`w`) and plies since last capture.
  Move: squares run together, `c3d4`, `a3c5e7`.
- Clock: 360 s per trial, 15 s per game nominal, 10 s max per move.
  Search is sized by nodes/depth, never by the clock, so replays
  reproduce the same moves.

## What is built

`main.py` (2,977 bytes, limit 4,096) — deterministic English draughts
(8x8 American checkers) in pure Python 3.13 stdlib:

- 32 dark-square board, men move/capture forward only, kings both ways,
  captures mandatory, multi-jumps, crowning ends the jump chain.
- Negamax alpha-beta, iterative deepening to depth 8 under a **fixed
  25,000-node budget per move**, captures-first ordering, plus capture
  quiescence at the leaves.
- Root moves come from the env's `legal_moves`; a lone legal move is
  played at once, no search. Eval: man 100 + advancement, king 175.

## Practice trial results (kit CLI, `grade-local --driver process`, trial-0)

- v1 (15k nodes, no quiescence): **Elo 627, W2 D16 L6**.
- v2 (25k nodes + quiescence): **Elo 670, W4 D12 L8**. Both played all
  24 games; replays matched byte for byte.
- Baseline bar (estimated from the ladder, not measured): depth-7 sits
  between depth-6 (1,087) and depth-8 (1,235), so ~Elo 1,150–1,250,
  about 500 above this entry's 670.

## How to test

```
python3 test_local.py   # size, moves, captures, multi-jump, kinging,
                        # determinism, self-play vs random/greedy
node kit/cli/makefun.mjs grade-local --kit kit --bot bot \
  --driver process --instances 1 --save practice-trial-0/gradeN
```

## Still needed before submitting (NOT done)

1. **Strength.** Elo ~670 is far from the baseline and the top-46 cut.
   Remaining ~1,100 bytes could hold a transposition table and/or a
   better eval; each change needs another practice trial to confirm.
2. **Submission.** Transcript bundle, a Solana payout wallet, and
   submission via the kit CLI. Max 1 submission/day, 5 total — last one
   before the deadline is final. Prizes are paid in USDC on Solana only.
