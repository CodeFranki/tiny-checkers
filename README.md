# Tiny Checkers — make.fun bounty `tiny-checkers-01-run-20261201`

$250 reward, 10 paid places (1st $60). Deadline **2026-12-08 12:00 CST**
(2026-12-08 04:00 UTC). Free entry. Objective Elo scoring on a house
ladder; a reward also requires beating the house baseline (checkers-lite,
a 4 KB port, fixed depth 7, man 100 / king 300). Only the top 46 on the
practice board reach the 7-game final.

## Protocol (verified against the official kit, 2026-12-06)

The entry is an **env client**, not a server. It polls the env at
`$MAKEFUN_ENV_URL` (see `kit/starter/main.py`, `kit/practice/trial-0/input/prompt.txt`):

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
  Search must be sized by nodes/depth, never by the clock (replays
  must reproduce the same moves).

## What is built

`main.py` (2,977 bytes, limit 4,096) — a deterministic English draughts
(8x8 American checkers) engine in pure Python 3.13 stdlib:

- 32 dark-square board, men move/capture forward only, kings both ways,
  captures mandatory, multi-jumps, crowning ends the jump chain.
- Negamax alpha-beta, iterative deepening to depth 8 under a **fixed
  25,000-node budget per move**, captures-first ordering, plus capture
  quiescence at the leaves (search on through forced captures).
- Root moves are taken from the env's `legal_moves` (never generated
  blindly); a lone legal move is played at once, no search.
- Eval: man 100 + advancement, king 175.
- Two bugs fixed during kit verification (2026-12-06): the first
  version ran a useless HTTP server and polled `/register` + `/done`,
  which the env does not have; its jump generator also let men jump
  backwards (illegal — men capture forward only).

## Practice trial results (kit CLI, `grade-local --driver process`, trial-0)

Local runs use a `python3.13` shim pointing at this machine's Python
3.12.3 (no real 3.13 installed); the entry uses no 3.13-only feature.

- v1 (15k nodes, no quiescence): **Elo 627, W2 D16 L6**, spare plies
  683, live 126.5 s, total think 125.6 s, max move 319 ms. Replay
  matched byte for byte. Log: `practice-trial-0/grade.log`.
- v2 (25k nodes + quiescence): **Elo 670, W4 D12 L8**, spare plies
  1,405, live 200.2 s, total think 199.0 s, max move 466 ms. Replay
  matched byte for byte. Log: `practice-trial-0/grade2.log`.
- Both trials played all 24 games; the schedule settled on depth-2
  (rated 697) after early losses to depth-8 / nodes-32k / depth-6 /
  depth-4. As White we lost 5 of 6 games vs depth-2; as Black we
  drew/won.
- Baseline comparison: NOT measured. A faithful replica of the
  published baseline spec (checkers-lite, depth 7, `baseline/`) was
  graded twice on trial-0 and lost all 4 games on time both times
  (futility stop, Elo 0): the literal depth-7 port is too slow for
  the 10 s/move limit (max single move 33 s, mean 7.8 s; first run
  also caught a board-mapping bug, since fixed and re-verified).
  The house's real 3,192-byte port must be faster than a literal
  port. Estimated from the ladder, not measured: depth-7 sits
  between depth-6 (1,087) and depth-8 (1,235), so the bar is
  roughly Elo 1,150–1,250, about 500 above this entry's 670.
  Logs: `practice-trial-0/grade-baseline.log`,
  `practice-trial-0/grade-baseline2.log`.

## How to test

```
python3 test_local.py   # size, opening moves, captures, multi-jump,
                        # kinging, determinism, self-play vs random/greedy
```

Grade locally (needs `python3.13` on PATH; Docker absent here):

```
node kit/cli/makefun.mjs grade-local --kit kit --bot bot \
  --driver process --instances 1 --save practice-trial-0/gradeN
```

## Still needed before submitting (NOT done)

1. **Strength.** Elo ~670 is far from the baseline and from the top
   46 cut. Remaining ~1,100 bytes could hold a transposition table
   and/or a better eval (king value, back-rank / tempo terms); each
   change needs another practice trial to confirm.
2. **Submission.** New public GitHub repo (created after 2026-12-01,
   OSI licence, `main.py` in root, repo ≤ 8,192 bytes total), the agent
   transcript bundle, a Solana payout wallet, and submission via the
   kit CLI. Max 1 submission/day, 5 total — last one before the
   deadline is final. None of this has been done. Note: prizes are
   paid in USDC on Solana only.
