# crypto-microstructure — a lab of Leo's Trading Firm

## Cloud sessions: pull requests only (rule set 2026-10-10)

The firm runs on Anupam's Mac; the cloud only sends pull requests. If this session is running in the cloud (claude.ai/code, a fresh
checkout with no `~/command-center` or `~/stock-radar` beside this repo):

- Work on a branch and open a pull request. Never push to `main`.
- Never run this repo's writers, scheduled jobs or agents, and never edit books, ledgers, forecasts, journals, state JSON or data files:
  their real state lives only on the Mac (much of it is gitignored), so a cloud copy is stale and partial.
- Never edit `command-center/council/issues.json` and never run `resolver.py`: the register is written on the Mac only.
- Code, tests and docs only. In the pull request, say what you could not verify without the Mac's data.
- A Mac session reviews every cloud pull request before it is merged.

**Paper only, always.** Sim-only until the Rule 7 gate; nothing here places, sizes or
advises a real trade. Rule 4 bars live short-dated options regardless.

**Before acting, read `~/command-center/THE_FIRM_BRAIN.md`** — the cross-lab canon of
paid-for mechanisms — and ask whether an entry names a defect this lab has not checked
itself for.

**The law of this repo:**
- Pre-registration is sacred: a rule is frozen when registered; improving it is a NEW
  registered variant (log it in `~/command-center/council/evolution_ledger.json` — an
  unlogged tweak is a mining violation), never an edit to a live rule.
- BENCH-002: a scored number is never rewritten. Disposals go through /void-row —
  match the book's existing void convention exactly, and prove the row left every
  hit-rate (allowlists, never denylists).
- n is counted in independent days/events, never rows, and every published n carries
  `clustered_by`. A mid is not a fill; a mark is not a result.
- Freshness is judged by the DATA'S own stamp (last_trade_time, book timestamp, file
  vintage) — never the wall clock, never a CDN rebuild time.
- Every zero states its reason. A monitor aimed at a missing file reports BROKEN, not
  a clean age. Empty books exist with headers.
- Benchmark: climatology / base-rate-matched null per horizon
- **CRYPTO-006 — the 1/5/15-minute direction forecasters are RETIRED (2026-10-02).** Ruled by Anupam ('go ahead', 2026-10-02 10:24 PT), adopting the recommended option, option (a) STOP.
  The question is ANSWERED, no skill: 147,819 scored forecasts, Brier skill -0.0135 / -0.0374 / -0.0908 at +1 / +5 / +15 min, all below the
  base rate (numbers: README top; the restore commands: `docs/SHUTDOWN_2026-10-02.md`). `com.anupam.crypto-minute` and `com.anupam.crypto-horizons` are
  unloaded; their plists sit in `~/Library/LaunchAgents/retired/`. **Do not restart them, and do not run `agent/minute_forecaster.py`
  or `agent/horizon_forecaster.py` by hand** (a manual tick appends to a frozen book). `agent/minute_forecasts.csv`,
  `agent/forecasts_5m.csv`, `agent/forecasts_15m.csv` and their state files are history, byte-pinned (sha256 in `docs/SHUTDOWN_2026-10-02.md`; the
  `_crypto006_` checks proposed in `PROPOSED_resolver_changes_CRYPTO-006.py` are integrated into resolver.py and run as
  `crypto006_executed` under CRYPTO-007): never edit, re-score or void a row (BENCH-002).
  A quiet scoreboard is the intended state, not a dead
  writer. The collector, the nightly rotation and the paper crypto desk (`~/crypto-desk`) keep running. A restart is Anupam's ruling.
  The flow agent's daily forecast was RE-AIMED by CRYPTO-008 (effective 2026-10-04): it files ONE standing volatility question on the recorded tape,
  `BTC-USD UTC-day high-low range on <D> ... exceeds 3.0%` (frozen X, base 0.435 over 23 eligible UTC days), with `agent/range_question.py`
  (`reference` / `file` / `resolve`; see `agent/AGENT.md`, THE STANDING QUESTION). Never type or score a row of that form by hand.
- The 1-minute book inflates 791×: n is HOURS, never rows. Learning/data tool, not a strategy.
**Standing rulings live in `~/command-center/council/issues.json` — grep it before
rewriting any recorded row.** Commit this repo at session end (push if it has a remote).
