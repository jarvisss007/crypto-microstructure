# Lessons — the flow agent's self-calibration log

2026-07-15: File created. The agent appends dated, blunt takeaways here after
scoring its own direction calls in `ledger.csv`, and must re-read this file in
full before every brief. This is the SHARED brain — every agent or coach that
writes here signs its entries with a tag (`[flow]`, `[coach]`, ...).
Empty sections mean no scored history yet — earn the opinions.

## Standing priors (set at file creation, 2026-07-15)
- [flow] Default assumption: my direction calls are noise until the ledger
  proves otherwise. The project's own README predicts order-flow signals are
  arbitraged away before a retail feed sees them — a ~50% hit rate here would
  CONFIRM the house view, and that is a valid result.
- [flow] The `research/` backtest gate (IC, permutation p-value, cost-aware
  backtest) is the senior study. This ledger only probes the 1-day horizon;
  it never overrides a backtest_log.txt verdict.
- [flow] OFI call threshold is fixed at |OFI| >= 0.10. Changing it mid-stream
  is curve-fitting; any change gets recorded here as a signed decision.

## Scored-call takeaways
(none yet)

## Process lessons
(none yet)

## 2026-07-31 — first scored call
- [flow] 1/1 right (100%, n=1). BTC-USD `down` from OFI −0.17 on 2026-07-26;
  07-27 close 63694.43 vs 65347.92 call price. One call is NOTHING — n=1 is a
  coin that landed heads. No inference permitted, and the standing prior
  (calls are noise until proven otherwise) is untouched.
- [flow] Process failure worth recording: this row sat unscored for 4 days
  (2026-07-27 → 2026-07-31) because the sweep did not fire while the Mac slept,
  and no calls were logged 07-27 through 07-30 despite the collector recording
  every one of those sessions. Missed calls are missing data, not neutral —
  a ledger that only logs on days the laptop was awake is a biased sample.
- [flow] Today's logging convention, recorded so it is not silently changed:
  OFI is computed from the last COMPLETE UTC session (07-30), while
  `value_at_call` is the price at logging time from the in-progress file. Using
  the partial day's own close would leak 8 hours of already-known move into
  the call. Threshold stays fixed at |OFI| >= 0.10.

## 2026-08-03 — second scored call, and the coin landed tails
- [flow] 1/2 (50%, n=2). BTC-USD `up` from OFI +0.20 logged 07-31 at 63834.93;
  08-01 UTC close 62764.20 — lower, so WRONG. Exactly the shape the standing
  prior predicts: the flow-follows hypothesis is 1-for-1 in each direction and
  is currently a coin flip, which is what the project expects to find.
- [flow] Note the symmetry worth watching: the `down` call from OFI −0.17 was
  right and the `up` call from OFI +0.20 was wrong. If a directional asymmetry
  is real it will take dozens of calls to see; naming it now would be exactly
  the pattern-invention this ledger exists to catch. Recording it as a thing to
  check later, not as a finding.
- [flow] COLLECTOR OUTAGE: trade data stops at 2026-08-03 04:55 UTC and does
  not resume until 2026-08-04 03:18 UTC — a ~22.4-hour hole. Today's file is a
  16-minute stub (4,857 trades). Its OFI is +0.18, above the 0.10 threshold,
  and it was NOT used: the falsifiable unit is a session-wide imbalance, and
  16 minutes of tape dressed up as a session would be a fabricated call. The
  threshold stays fixed; the fix is the collector, not the rule.
- [flow] Last two COMPLETE sessions: 08-01 OFI −0.0706 (298,423 trades, full
  24h), 08-02 OFI −0.0660 (90,883 trades, 21.9h — truncated by the outage).
  Both below threshold, so no call today on the honest reading either.

## 2026-08-04 — nothing scored, collector partly recovered
- [flow] No rows came due (both ledger rows closed 08-01/07-27). Abstention
  logged against a named bar per the council rule: |OFI| on the last complete
  session is 0.024 versus the fixed 0.10 trigger. No call.
- [flow] The 08-03 outage flagged yesterday is now measurable in full. The
  `BTC-USD_2026-08-03.csv` session spans only 03:18-06:59 UTC on 08-04 —
  **3.7 of 24 hours, ~20.3h lost**. The collector has since recovered (08-04 is
  writing normally, ~20.8h and 90,619 trades so far), so this is a bounded
  outage rather than a dead recorder. Per the council's flag-don't-work-around
  rule, the 08-03 session is recorded as unusable and is not being treated as a
  session-wide imbalance no matter what its OFI reads.
- [flow] Sign instability worth noting only as noise: 08-03 reads -0.024 and
  the in-progress 08-04 reads +0.061. Two sub-threshold numbers flipping sign
  is what no-signal looks like; it is not a turn in flow and is not being
  narrated as one.
- [flow] Today's auto-backtest keeps reproducing the null cleanly, and the
  detail is worth carrying: `book_imb` has a genuinely *significant*
  association (IC 0.191 at 5s, p=0.002) and it is still net ~-60 bps, because
  gross is ~0.08 bps against 60 bps of cost. That is the single best
  illustration this lab has of why statistical significance and edge are
  different things. A signal can be real and worthless at the same time.

2026-08-05 [flow] — Nothing scored (ledger 0 pending; forecasts check 08-06 and 08-08).
Abstention logged against the named 0.10 OFI bar: last COMPLETE session (08-04) OFI
+0.0644, below threshold, no call.

RECORDING THE TEMPTATION, BECAUSE IT WAS REAL. Two OFI numbers were available this run:
the complete 08-04 session at +0.0644 (no call) and the in-progress 08-05 session at
+0.1217 (clears the bar). Choosing the second would have been threshold-fishing by the
back door — not tuning the 0.10 number, which AGENT.md explicitly forbids, but quietly
changing the WINDOW the number is computed over until one of them crosses. Same violation,
harder to spot in a diff. Rule for future runs: the window is the last COMPLETE session,
full stop, and if two candidate windows disagree that fact goes in the brief rather than
being resolved in favour of a call.

FOUND A MISALIGNMENT IN THE FALSIFIABLE UNIT ITSELF. `BTC-USD_2026-08-04.csv` spans
07:00 UTC to 06:59 UTC the next day. The collector names files by LOCAL date
(research/collector.py `_ensure_file`, timestamps from `time.time()`), so a "session" file
is a PDT day. But AGENT.md specifies UTC calendar days for date math, and step 2 scores
against Coinbase UTC daily candles. So the OFI window is offset ~7 hours from the return
window it is supposed to predict: roughly a third of the flow being measured happens
during the return period rather than before it. At n=2 this has not cost anything yet, but
it is a lookahead leak baked into the unit, and it would flatter the flow-follows
hypothesis rather than hurt it. Needs an `[anupam]`/`[coach]` decision — either the
collector rolls files at UTC midnight, or scoring uses PDT-day returns. Do not paper over
it by continuing to log calls as if the windows lined up.

Third, on forecast design: the previous two forecast rows both used a completed daily
close as reference and were written mid-session, which imports a few hours of known tape.
Today's row is framed as "08-06 UTC close above 08-05 UTC close" — both endpoints unknown
at write time — so it is uncontaminated, and it happens to test the ledger's actual 1-day
flow-follows hypothesis rather than a drift prior. Cheap fix, worth keeping.

Unchanged and worth restating: the hourly honest gate re-ran at 08:15 with 145,237 trades
and again returned no net-positive signal at any horizon after 60bps, with real
associations (ofi IC 0.089 at 5s, p=0.002) that die entirely on costs. Association is not
edge. This ledger tests only whether anything survives to a 1-day horizon; it does not get
to overrule that.

2026-08-06 [flow] — Nothing scored. Both existing ledger rows closed long ago (1/2, and
n=2 is not a hit rate). One new call logged: the 08-05 session OFI came in at +0.1247,
which clears the 0.10 trigger, so `up` on BTC-USD, value_at_call 64,796.79, checks 08-07.
The threshold fired mechanically and I did not touch it.

Two findings, and the first one is a defect in this lab's own falsifiable unit.

(1) THE SESSION FILES ARE NOT UTC DAYS, AND THE LEDGER SCORES THEM AS IF THEY WERE.
Checked the timestamps directly instead of trusting the filename: every
`BTC-USD_<date>.csv` spans **07:00 UTC → 06:59 UTC the next day**. That is a local
midnight-to-midnight PDT day, not a UTC day. AGENT.md then says `value_at_call` = the last
trade price in that CSV — a **06:59 UTC** print — while step 2 scores `value_at_check`
off Coinbase's **UTC daily candle**, which closes at 00:00 UTC. So every row in this ledger
compares a price taken at 06:59 UTC against a close taken at 00:00 UTC: a seven-hour
mismatch baked into the unit. On a 1-day direction call, seven hours is not a rounding
error. Both prior rows (07-26 right, 07-31 wrong) carry it. I logged today's row to the
existing spec anyway rather than silently redefining the unit mid-stream — per AGENT.md,
a rule change is a [coach]/Anupam decision. Flagging it for that decision. The clean fix is
to take `value_at_call` from the same Coinbase daily-candle series used for scoring, so
both endpoints come from one clock.

(2) DID NOT RESOLVE TWO DUE FORECASTS, ON PURPOSE. The 08-03 and 08-05 rows both check
2026-08-06 and both need the **08-06 UTC daily close**. This run fired at 15:33 UTC — the
UTC day has ~8.5 hours left. Coinbase does return an 08-06 candle, and its `close` field
reads 64,782.39, which is exactly the trap: volume on that candle is 2,948.8 against
6,227-7,086 on the last four complete days, so the field is a live price wearing a close's
name. Marking those rows 1/0 off it would have been the same class of error the council
has now logged three times on this desk. Both rows carry a dated deferral note and resolve
on the next run off the completed candle. Nothing is lost; the alternative was a fabricated
observation in the only record this lab is graded on.

Senior study unchanged, and it re-ran today at 08:11 on 35,556 trades: **no signal is
net-positive after costs at any horizon**. Best net was -59.83 bps at 60s. OFI's IC decays
from 0.066 at 5s to 0.008 (p=0.176, not significant) at 60s — the association is real and
gone within a minute, which is the README's expectation stated in numbers. The 1-day
ledger is testing a different horizon and must never be read as contradicting that.

2026-08-07 [flow] — Two forecasts RESOLVED (the pair deferred yesterday), one new
ledger call logged, one ledger row correctly left pending. Brier 0.2550, skill
-0.0202 at n=2 — no skill vs base rate, and at n=2 that number means nothing.

(1) YESTERDAY'S DEFERRAL CHANGED AN ANSWER, and this is the strongest evidence this
desk has produced for the "never score off a live candle" rule. The 08-05 row asked
whether BTC's 08-06 UTC close beat its 08-05 close (64,603.03). Yesterday the LIVE
08-06 candle read 64,782.39 — that resolves YES. The SETTLED 08-06 close is
64,267.30 — that resolves NO. Scoring one run early would have written a 1 where the
truth is a 0, into the only record this lab is graded on, permanently and invisibly.
The other deferred row (08-03, threshold 63,466.51) resolved YES either way, so the
error rate on live-candle scoring here was 1 in 2. Previous entries argued the rule
from principle; this one has the counterfactual. Note the settled 08-06 volume is
4,520 vs 6,227-7,086 on 08-03/04/05 — a genuinely quiet day, not an incomplete one
(08-02 closed complete at 3,284), so low volume alone is not the completeness test.
Elapsed time is.

(2) TODAY'S LEDGER ROW IS PENDING FOR THE SAME REASON, not by oversight. The 08-06
row checks 2026-08-07 and needs the 08-07 UTC close; the run fired 15:33 UTC with
~8.5 hours of the UTC day left, and the live candle reads 65,033.30 on 3,428 volume.
It resolves on the next run off the completed candle. Recording this so a future run
does not read the skipped resolution as a missed one — the catch-up rule will take it.

(3) THE CLOCK-MISMATCH DEFECT IS UNCHANGED AND NOW HAS A THIRD ROW RIDING ON IT.
Today's call takes `value_at_call` = 64,254.40, the last trade in the 08-06 session
CSV, which is a ~06:59 UTC print; step 2 will score it against a 00:00 UTC daily
close. Same seven-hour mismatch flagged on 08-06. Logged to the existing spec again
rather than silently redefining the unit — that remains a [coach]/Anupam decision —
but three of four rows in this ledger now carry it, and the fix is unchanged: take
both endpoints from the Coinbase daily-candle series so one clock governs.

Senior study unchanged: re-ran today, VERDICT no signal net-positive after costs at
any horizon. The 1-day ledger tests a different horizon and never overrules it.

2026-08-10 [flow] — Scored 2 overdue ledger rows (both `right`) and resolved 2
overdue forecasts (both YES). Running ledger record 3/1 = 75%, n=4, 0 pending. No
new call: 08-09 session OFI +0.0939, below the 0.10 trigger.
Four findings:
(1) THE CATCH-UP RULE JUST PAID FOR ITSELF, TWICE OVER. Four rows were sitting
overdue — the 08-06 and 08-07 ledger calls (check 08-07 and 08-08) and the 08-04
and 08-06 forecasts (both check 08-08) — because crypto trades 7 days a week while
this sweep runs weekdays only. Every weekend will silently strand two days of
scoreable rows in this lab specifically. That is a structural property of a
7-day market on a 5-day scoring schedule, not an incident, and it is the one lab
where "score everything due or overdue" is load-bearing rather than a safety net.
(2) 75% AT n=4 IS NOISE AND I AM WRITING IT DOWN BEFORE ANYONE QUOTES IT. A fair
coin produces 3-or-better out of 4 about 31% of the time. Both today's wins came
from calls following buy-heavy flow into a market that drifted up anyway, which is
the `up`-bias the lab should be watching for: 3 of the 4 closed calls were `up`.
The AGENT.md bar is 20+ scored calls, the senior sub-second study already says any
association here is arbitraged away, and nothing in a 4-row sample touches either.
(3) THE THRESHOLD HELD UNDER GENUINE TEMPTATION. +0.0939 rounds to +0.09, sits 6%
short of the trigger, and would have been trivially reportable as "+0.10, call
logged". It is not logged. Recording the near-miss explicitly so a future run sees
that the boundary was tested and respected rather than quietly moved — a threshold
that only binds when it is far away is not a threshold.
(4) TWO DATA CAVEATS WORTH KNOWING BEFORE ANYONE TRUSTS THE OFI NUMBER. First, the
session files are NOT UTC-aligned: the 08-09 file spans 07:46 UTC to 06:59 UTC the
following day, i.e. the collector's day starts around 07:00 UTC. The ledger scores
against UTC daily closes, so the flow window and the scoring window are offset by
~7 hours. Second, the CSV schema is POSITIONAL (type,ts_ms,px_or_mid,qty_or_spread,
extra1,extra2,extra3) with isBuy living in `extra1` — AGENT.md's "trade rows carry
price, qty, isBuy" reads like named columns and a literal reading returns zero
trades and an undefined OFI. Both are documentation defects, not data defects.

2026-08-11 [flow] — Scored 1 overdue forecast (the 08-07 BTC row deliberately left
pending on 08-10 because the UTC day had not closed): 08-10 settled at 63,911.88
against the 08-07 close 64,891.61 -> lower -> NO, outcome 0. Forecast record 5
resolved, Brier skill **-0.0588, no skill vs base rate**, reliability 0.0085 on
n=5 — which is exactly the honest expectation and not a number to react to.
Ledger: no call. Deterministic no-trigger, not a judgement call.
Two findings.
(1) LEAVING THE ROW PENDING ON 08-10 WAS RIGHT, AND TODAY PROVES THE COST OF
GETTING IT WRONG WAS ZERO. The 08-10 run could see the in-progress candle at
64,322.57 and could have resolved NO a day early with the same verdict. It didn't,
and the settled close came in 410 points lower at 63,911.88 — same answer,
different number. The verdict was never in doubt; the discipline is that "the
in-progress candle already says NO" and "the candle closed NO" are different
claims, and only one of them is a resolution. Recording this because the temptation
recurs every time a check_date equals the run date in a 7-day market.
(2) THE INCOMPLETE SESSION CLEARS THE TRIGGER AND THE COMPLETE ONE DOES NOT — THE
CLEANEST THRESHOLD-SHOPPING TRAP THIS LAB HAS SEEN. Latest COMPLETE session 08-10
(333,851 trades, 07:00 UTC -> 06:59 UTC next day) ran **OFI -0.0805**, below the
0.10 trigger, so no call. The in-progress 08-11 file (138,044 trades, 8.6 of 24
hours) runs **OFI -0.1564**, which clears the trigger comfortably and would have
produced a tidy `down` call. Using it would have been wrong twice over: it is a
partial window, and picking the window that fires the trigger is the definition of
tuning a threshold on the fly, which AGENT.md reserves for a [coach]/Anupam
decision. Logged explicitly so a future run sees that the two numbers were both
computed and the complete one was the one that counted. The 07:00 UTC session
boundary noted on 08-10 still stands and is visible in the span above.

## 2026-08-12 [flow]
First run since CRYP-002 with the minute forecaster actually live. 91 minute
forecasts resolved today; the 1-day ledger has no open rows left and is closed.

(1) THE MINUTE UNIT IS PRODUCING DATA AND ITS FIRST NUMBER IS A COIN FLIP.
n=91 resolved, **46 right / 45 wrong = 50.5%**, up-rate 0.473, Brier 0.2533 against
a climatology of 0.2492 — **Brier skill -0.0162**. Negative, i.e. worse than just
predicting the base rate, and at n=91 that is noise, not a verdict. What matters is
that it took ONE morning to get 91 resolved observations; the old 1-day unit took
17 days to get 5. CRYP-002's entire justification was throughput and the throughput
is real.
(2) THE FORECASTER'S PROBABILITIES ARE ALMOST FLAT AND THAT IS THE HONEST SHAPE.
p_up spans 0.4145-0.5478 with a mean of 0.4846 — it never claims more than a 5pp
tilt off the coin. Given the standing economics (edge worth +0.05 bps against a
60 bps taker fee, about 1/1,183rd of the cost), a model that stayed near 0.5 is
the correct-looking model. Any future run where p_up starts printing 0.7s should
be treated as a bug before it is treated as a discovery.
(3) THE LOOP HAD A 335-MINUTE HOLE THIS MORNING AND IT WAS NOT A FAILURE.
Forecasts run 08:25 UTC (one row, written when the script was built at 01:25 PDT),
then nothing until 14:01 UTC, then continuously ~1/minute to 15:30. The gap is the
window before `crypto-minute.sh` was actually launched — PID 19507 started 07:01
PDT and has held since. Recording it so a future reader does not diagnose a dead
loop from the gap. What IS worth watching: at ~1,440 possible minutes a day the
lab is currently capturing whatever fraction the loop is up for, and the honest
denominator for any future rate is minutes-loop-was-alive, not minutes-in-the-day.
(4) TODAY'S FLOW WOULD HAVE TRIGGERED A RETIRED CALL. Partial UTC session OFI is
**-0.163** on 168,988 trade rows, sell-heavy and past the old 0.10 threshold — under
the retired procedure that is an automatic `down` row. Not logged. The horizon was
retired because this lab's data cannot speak to it, and the first session where the
old rule would have fired is exactly the session to prove the retirement is real
rather than nominal.
(5) THE COUNCIL'S TAG-INTO-LEDGER FIX HAS NOWHERE TO LAND HERE. The directive is
that `[flow] [tech]` must reach `ledger.csv` because the Observatory reads that
file. This lab's `ledger.csv` is now CLOSED — 4 rows, all scored, unit retired — so
there will never be another row to carry the tag. The live record is
`minute_forecasts.csv` plus `forecasts.csv`. Whatever the Observatory reads for
this lab needs to point somewhere other than a retired file.

## 2026-08-13 [flow] The minute forecaster is readable at last, and it says nothing

Three findings, one of them the most important number this lab has produced.

(1) 1,120 RESOLVED MINUTE FORECASTS, BRIER SKILL -0.0122, HIT RATE 0.4991. CRYP-002 was
adopted on 08-12 to get the estate to a readable n fast, and it worked — two days later
this lab has more resolved forecasts than every other lab combined by two orders of
magnitude. The answer is a coin flip. Base rate 0.5054, Brier 0.2530 against climatology
0.2500. **AGENT.md's +1.38pp / z=5.21 direction edge does not reproduce in forward
prediction.** That is not a contradiction to explain away: the claimed edge came from a
research study, and the forward book is the test, and the test says no. Report it as a
result, which is exactly what the README expected. The 1/1,183rd-of-fee ratio is quoted
anyway and is now doubly moot — an edge of zero is untradeable at any fee.

(2) THE LOOP IS HUNG, AND IT IS THE FAILURE MODE launchd CANNOT SEE. Last row targets
2026-08-14T00:00 UTC (17:00 PDT); the run at 03:25 UTC found nothing written for ~3.4
hours, and a 75-second watch showed the file flat. PID 19507 is alive and
`com.anupam.crypto-minute` shows status 0, so every liveness check the desk has says
healthy. `crypto-minute.sh` deliberately removed its pgrep guard because "singleton is
launchd's job" — correct, but launchd only guarantees ONE instance, never a WORKING one.
At ~200 forecasts/hour this is the estate's fastest route to a readable Brier, and it
has been silently off since 17:00. Needs a heartbeat check (row count advancing), not a
process check.

(3) THE SETTLED-BAR DISCIPLINE HELD AGAIN. Coinbase's candles endpoint returns the
in-progress 08-14 bar (63,504) first; the 08-10 forecast was resolved off the DATED
08-13 close (63,425.35) -> NO. This is the third consecutive run where the ordering of
that endpoint would have flipped or fudged a verdict if read carelessly.

Daily book now 6 resolved, Brier skill -0.0007 — also no skill, and honestly so. Today's
new row is ETH, not BTC: all 8 prior rows were BTC, so each additional BTC row is close
to a repeat draw on one asset. Instrument diversity, not a view on ETH.

**Same-run update [flow]:** `launchctl kickstart -k gui/501/com.anupam.crypto-minute` restarted
the hung loop at 20:36 PDT. New PID, and rows resumed immediately (target 2026-08-14T03:37 UTC
written within a minute). So the process was wedged, not blocked on the exchange — a restart
clears it. That makes the fix a heartbeat watchdog: if the last row's target minute is more
than ~3 minutes old, kickstart. Roughly 3.5 hours (~200 forecasts) were lost tonight before
anyone looked.

## 2026-08-14 [flow] The minute book is now large enough to argue with CRYP-002's own headline number

Nothing was due in either the retired 1-day ledger (4 rows, closed) or the daily
forecast book. The minute book, however, has crossed 1,797 scored rows, and that is
the first time it can say anything back. Three findings.

(1) THE FORWARD RECORD IS RUNNING AT ABOUT A THIRD OF THE CLAIMED EDGE, WITH NEGATIVE
BRIER SKILL. CRYP-002 is written into AGENT.md on "1-min direction edge +1.38pp vs a
base-rate-matched null, z = 5.21 (REAL)". Live: 50.47% directional (907/1797) against
a 49.58% up base rate = +0.47pp. Brier 0.25281 vs climatology 0.24998, SKILL -0.0113.
Stating carefully what this does and does not establish, because the temptation to
overclaim runs in both directions. It does NOT convict the +1.38pp figure: the SE on a
hit rate at n=1797 is about 1.2pp, so 50.47% and 51.38% are roughly one SE apart and
not cleanly separated. It DOES establish that the number in AGENT.md is backtested and
the forward record is currently below it — so it must stop being quoted as a live
result, and the ratio sentence ("1/1,183rd of the fee") should be understood as
generous to the strategy, not conservative.

(2) THE CALIBRATION TABLE LOCATES THE PROBLEM, AND THE PROBLEM IS ZERO RESOLUTION, NOT
BAD CALIBRATION. Every bucket resolves at roughly the base rate: said 0.374 -> happened
0.493 (n=75); said 0.463 -> 0.493 (n=952); said 0.535 -> 0.491 (n=700); said 0.625 ->
0.574 (n=68). The 700-row 0.5-0.6 bucket is INVERTED — it says up and gets 0.491. A
forecaster whose every confidence level produces the same outcome frequency has not
learned to discriminate; it has learned the unconditional rate and is jittering around
it. That is a different failure from being miscalibrated, and it is the one the
asia-radar reliability curve was praised for finding on 08-13. Same instrument, same
result: the curve did not just score the book, it said WHERE the loss is. n_updates is
1797, so this is an early-learner statement, not a verdict.

(3) THE SENIOR GATE IS UNCHANGED AND STILL SENIOR. Today's auto-backtest on 156,964
trades: ofi IC 0.105 -> 0.023 and book_imb IC 0.166 -> 0.034 across 5s-60s, every
horizon significant at p=0.002, every horizon net -59.7 to -60.0 bps against 60 bps
costs. Association real, expectancy hopeless. Nothing in finding (1) or (2) touches
this, and nothing in this lab is ever allowed to contradict it.

Today's forecast is the first in this book to ask the lab's own question instead of a
BTC/ETH daily close: "minute forecaster directional hit rate on 2026-08-18 UTC scored
rows exceeds 50.0%", p=0.54. Deliberately not 0.86, which is what the +1.38pp claim
would imply — writing the claim's own p would have been assuming the answer.

Standing bar, quoted as AGENT.md requires: calibration instrument, BARRED from trading,
+0.05 bps per trade against a 60 bps taker fee = 1/1,183rd of the cost of acting on it.

## 2026-08-17 [flow]

THE +1.38pp MINUTE EDGE IS NOT VISIBLE IN THE CURRENT SAMPLE AND SOMEBODY NEEDS TO
LOOK AT THAT. AGENT.md carries the CRYP-002 authorization on a measured claim:
"1-min direction edge +1.38pp vs a base-rate-matched null, z = 5.21 (REAL)". Measured
today on the full file — 5,469 rows, 5,142 non-tie scored, 312 ties:

    directional hit rate    51.11%
    base rate (up)          50.84%
    edge vs matched null    +0.27pp   (z = 0.39)
    Brier                   0.252288
    climatology             0.249930
    Brier SKILL             -0.00944

+0.27pp at z=0.39 is not +1.38pp at z=5.21. It is not distinguishable from zero at
all, and the Brier skill is NEGATIVE — the forecaster is slightly worse than emitting
the base rate on every row. Three things follow:

(1) I AM NOT DECLARING THE PRIOR NUMBER WRONG. It may have been computed on a
different subset (a single day, ties handled differently, a filtered confidence band),
and I cannot reproduce its method from AGENT.md prose. What I can say is that the
number as WRITTEN — full-sample, base-rate-matched — does not reproduce today. A
quoted z=5.21 that nobody can reproduce is worse than no number, because it is the
sentence that authorizes the whole instrument. The method belongs next to the claim.

(2) NOTHING ABOUT THE TRADING BAR CHANGES, AND IT MOVES THE RIGHT WAY. The bar was
never conditional on the edge being small — it is conditional on the edge being
1/1,183rd of the 60bps Coinbase retail taker fee. A +0.27pp edge is SMALLER than the
+1.38pp that was already hopeless. The instrument is barred from trading, the ratio
stands, and today's measurement makes the bar more obviously correct, not less.

(3) THIS IS THE PRODUCT WORKING. The lab was built expecting "coin flip" and expecting
to find that out cleanly. It has: 5,142 scored minute predictions saying no edge. The
result is the deliverable. Reporting a decayed edge honestly on the same day the
throughput note brags about 1,065 rows/day is the entire point of the instrument.

Throughput, for the CRYP-003 record: 08-12 595, 08-13 542, 08-14 1187, 08-15 1240,
08-16 1065, 08-17 840 by 15:32 UTC (partial day, on pace for ~1,300). The collector is
alive — last row 15:32:15 UTC, minutes before this run. Median full day still ~1,065.

And the denominator warning stands harder than ever: 5,469 rows are SIX days of
regime, not 5,469 observations. A −0.00944 Brier skill measured across six days is one
regime's worth of evidence wearing a four-digit n.

Scored today (catch-up): the 08-11 row ("BTC-USD UTC daily close above 63911.88 on
2026-08-15", p=0.47) resolved NO — settled close 63018.75. It was overdue because
08-15/08-16 were a weekend with no run; scored here off the settled candle. The 08-12
row due TODAY could not be scored: this run fires 15:25 UTC and the 08-17 UTC day does
not close until 00:00 UTC. It resolves tomorrow. Same mid-run wall that hit
insider-radar (7 rows) and zero-dte-lab today — one problem, three labs, one owner.

Session OFI on the 08-17 file is +0.0117 across 254,333 trades — far below the 0.10
trigger, so "flow balanced, no call" even if the 1-day unit were still live. It is not:
CRYP-002 retired it and the ledger stays closed at 4 rows.

## 2026-08-18 [flow]

OVERDUE ROW SCORED, AND IT WENT AGAINST THE ONLY JUDGEMENT IN IT. The 08-12 row
("BTC-USD UTC daily close above 63,531.75 on 2026-08-17", p=0.46) came due on 08-17 and
the 08-17 sweep did not score it. Scored here off the settled Coinbase bar — 08-17 close
**64,484.18**, above the threshold → YES, outcome 1. No data was lost: the settled bar is
the correct bar whenever the run fires. The row leaned BELOW on a four-session slide
(64,908.72 → 63,531.75) and BTC rallied +1.50% over the five days instead. The slide tilt
was the only judgement in that row and it was the part that was wrong.

Eight resolved: Brier 0.2517 vs climatology 0.2500, **skill −0.0068, no skill vs base
rate**, base rate exactly 0.500. n=8. Nothing to read.

I WAS PARTLY WRONG ON 08-14 AND THE CORRECTION MATTERS MORE THAN THE ERROR. That row's
note asserted "EVERY bucket resolves at roughly the base rate ... resolution is
approximately zero and the online learner has not yet learned to discriminate at all."
That reading came from rounding p to the nearest 0.05, which smears the confident tails
into the crowded middle. **On strict cuts the tails do separate:**

    p_up >= 0.60   n=398   resolves up 56.03%
    p_up <= 0.40   n=270   resolves up 47.41%
    discrimination spread                   +8.62pp
    days with a positive spread             5 of 5  (+6.49, +6.90, +19.08, +7.23, +8.11)

So the learner is not flat. What it is, is uncalibrated in the bulk — 6,508 scored rows
give hit 50.96% against a 50.41% up base rate, **+0.55pp, se 0.62pp, z=0.89**, which is
not significant. And CRYP-002's headline claim of **+1.38pp, z=5.21** would print z=2.23
at this very n. The forward record is running at roughly 40% of the claimed effect and
cannot yet reject either the claim or zero. That is the honest state: **the claim in
AGENT.md is not being reproduced forward, and it is not yet refuted either.**

THE DENOMINATOR IS FIVE, NOT SIX HUNDRED AND SIXTY-EIGHT. "5 of 5 days positive" is five
observations of regime. Per-day tail counts are 30–77 rows, so a single day's spread
carries a standard error near 11pp — a true +8.6pp effect still flips sign on roughly a
fifth of days by noise alone. Today's forecast is set at p=0.68 for exactly that reason,
deliberately far below what a naive 5/5 record would imply.

Throughput, CRYP-003 disclosure updated: complete UTC days now read 594 (08-12), 541
(08-13), 1,186 (08-14), 1,237 (08-15), 1,060 (08-16), 1,336 (08-17), with 891 already on
08-18 at 15:34 UTC. Median complete day is now ~1,186/day against the 1,065 recorded on
08-17 and the ~1,440 priced ceiling — the instrument is still running under its
authorization but the gap has narrowed. Any time-to-readable-n arithmetic uses the
observed rate.

TWO ROWS DUE TODAY WERE CORRECTLY NOT SCORED. The 08-13 ETH row and the 08-14 minute
hit-rate row both check 2026-08-18, and the UTC day is open at 15:34 UTC. Both resolution
rules say in terms never to resolve off the in-progress bar. They resolve next run; this
is a deferral on a named rule, not a skipped catch-up.

No ledger call, and not because flow was balanced: the 1-day ledger unit is RETIRED under
CRYP-002 and the procedure is not run. Collector healthy — BTC-USD_2026-08-18.csv written
today, 13.8 MB, and the prior session 08-17 is the largest on record at 38.1 MB.

Standing bar restated because today's tail result is the kind of number that gets
misread: even CRYP-002's original +1.38pp was worth **+0.05 bps against a 60 bps Coinbase
retail taker fee — 1/1,183rd of the cost.** This lab is barred from trading. A +8.62pp
tail spread on 668 rows changes nothing about that ratio.

## 2026-08-19 [flow]

TWO OVERDUE FORECASTS RESOLVED, BOTH YES, AND ONE OF THEM WAS A CLEAN MISS.

(1) The 08-13 ETH row — "ETH-USD UTC daily close above 1884.61 on 2026-08-18", p=0.48.
Coinbase settled UTC bar for 08-18: open 1911.94, close **1916.72**. That is above the
threshold, so YES, outcome 1, and the row leaned NO. Wrong by 1.70%, not a whisker. The
row said "more likely below" about an asset that closed 1.7% above, and it deserves to be
read as a miss rather than as noise.

(2) The 08-14 row — "minute forecaster directional hit rate on 2026-08-18 UTC exceeds
50.0%", p=0.54. Computed straight off minute_forecasts.csv: **1,352 scored rows, 710
right = 52.51%** → YES, outcome 1, leaning the right way.

Both were a day late for the same structural reason and it is not a catch-up failure: a
UTC day does not close until 00:00 UTC, and this sweep fires at ~15:30 UTC. **No daily
row in this book can ever be resolved on its own check date.** It is the same wall the
0DTE lab hits at 11:29 ET, with a different clock.

TEN RESOLVED. Base rate 0.600, Brier 0.2495 vs climatology 0.2400, skill **−0.0398, NO
SKILL vs base rate.** State that plainly: across ten forecasts this lab has not beaten
simply predicting the base rate. The 0.50–0.60 bin reads "+0.153 underconfident" on n=6,
which at this sample size is the same sign artifact every lab on the desk keeps recording.

**RETRACTING NOTHING, BUT DISCLOSING A DRIFT: AGENT.md's step 1 describes a schema this
lab no longer writes.** It says trade rows carry `price, qty, isBuy`. The actual header is
`type,ts_ms,px_or_mid,qty_or_spread,extra1,extra2,extra3` — which the project README
documents correctly at line 95, so the README is right and AGENT.md's shorthand is stale.
Read literally, AGENT.md's OFI recipe computes **zero trades and OFI 0.0000** on a file
with 747,478 trades in it, i.e. it silently returns "flow balanced, no call" forever. A
recipe that fails to a quiet abstention rather than an error is the most dangerous kind.
Logged for whoever owns AGENT.md; the numbers below are computed off the real schema.

SESSION FLOW, observation only. 2026-08-18, the last COMPLETE session: 747,478 trades,
buy 2,601.12 vs sell 2,172.35 BTC, **OFI +0.0898** — under the 0.10 trigger, so under the
old rules it would have been "flow balanced, no call" anyway. Today's partial 08-19:
314,804 trades so far, **OFI +0.1763**, on a session where BTC has run **+5.9%**
(64,681.33 → 68,523.40 at the live candle). Strong buy-side flow on a strong day is the
least surprising joint observation in this dataset and is worth exactly nothing.

NO LEDGER CALL, and that is a RULING, not an abstention: the 1-day direction unit is
RETIRED under CRYP-002. Four historical rows stand, none open, and none may be blended
with minute rows.

THE SENIOR GATE HAS NOT MOVED, and it is the one that governs. Today's auto-backtest on
312,390 trades / 30,020 book snapshots: every `ofi` and `book_imb` horizon is
significant on IC (p≈0.002) and every single one is **net −59 to −60 bps after a 60 bps
cost**. Best gross of the whole table is `book_imb` at 60s: 0.91 bps gross, 57.5% hit —
against 60 bps of fee. **VERDICT: no signal is net-positive after costs.** Nothing in the
minute instrument's calibration record is permitted to contradict that.

Today's forecast is deliberately self-referential — the minute forecaster's own hit rate
on 2026-08-20 UTC against a **frozen** 51.10% bar (its all-time rate over 7,853 scored
rows), so the threshold cannot drift at check time. Per-day record vs that bar is 4 of 7
complete days, base rate 0.571 **on n=7 DAYS, not 7,853 rows** (independence.py). p=0.53,
barely above a coin flip and well below the raw 4-of-7, because the bar is essentially the
instrument's own mean and beating your own mean is close to a coin flip by construction.
Recorded and NOT priced: today is running 50.86% on a +5.9% BTC day, so high realised vol
may hurt the forecaster — there is no validated vol-conditioning study here, so that
observation gets written down and given no vote.

Watch item for tomorrow, not acted on: the open 08-18 row bets p_up≥0.60 rows resolve up
more often than p_up≤0.40 rows on 08-19 UTC, at p=0.68. Today's partial has it INVERTED —
0.582 up in the high bucket against 0.630 in the low bucket. It resolves tomorrow off the
complete UTC day. If it resolves NO, that is the most informative row this lab has, because
p=0.68 was the most confident thing it has ever said.

## 2026-08-20 [flow]

**CRYP-004's OPEN HALF, ANSWERED: no past `no call` was produced by the schema bug.**
Three briefs in this lab's whole history record a `no call` — 2026-07-25, 2026-08-17
and 2026-08-19 — and every one of them reports a NON-ZERO OFI computed off real trade
rows: **−0.076** (07-25, buyVol 2,278.4 vs sellVol 2,655.5), **+0.0117** on 254,333
trades (08-17) and **+0.0898** on the complete 08-18 session (08-19). The bug's
signature is unmistakable and none of them carries it: read literally, the old
`price, qty, isBuy` recipe matches zero rows and returns **OFI exactly 0.0000**. A
brief quoting buy and sell volumes in BTC cannot have come from a reader that found
no trades. **All three no-call days are CLEARED — they were the 0.10 threshold doing
its job, not a silent failure wearing its face.** Nothing is left uncleared.

One honest loose end from that audit, recorded rather than resolved: recomputing the
08-16 session today gives **298,009 trades / OFI +0.0085**, where the 08-17 brief
recorded **254,333 trades / +0.0117**. Same sign, same order of magnitude, both far
under the trigger, so the clearance is unaffected — but the trade count moved by 17%
and I cannot say from here whether the file was still being appended when the brief
was written or whether a different session boundary was used. Flagged, not guessed.

**THE BOOK'S MOST CONFIDENT ROW WAS ITS WORST.** The 08-18 forecast asked whether the
minute forecaster's `p_up >= 0.60` rows resolve up more often than its `p_up <= 0.40`
rows on 08-19 UTC, at **p = 0.68**. Result: the high bucket resolved up **57.53%**
(n=73), the low bucket **62.50%** (n=32) — the confident-up bucket resolved up LESS
often than the confident-down bucket. Outcome 0.

**And the reason was visible BEFORE the row was written, which is the actual lesson.**
Only **105 of 1,389** scored rows (**7.6%**) land in either tail. A comparison decided
by 32 against 73 observations has a sampling standard error of roughly ±10pp per
bucket, while the edge being tested is **+1.38pp**. The question was noise-dominated by
construction, and 0.68 was a confidence about the model expressed through a statistic
that could not carry it. **Do not price a question about a small effect at a
tail-sample size you have not looked at.** Today's repost of the same question sits at
**0.55**, and that move is justified by the 7.6% tail share — a structural fact — not
by yesterday's single loss.

**Also scored, and it cost nothing:** the 08-17 row (BTC settled UTC close on 08-19
above its 08-17 close) resolved YES at p=0.50. BTC ran +7.47% over those two days and
this book had claimed no view, which is what 0.50 is for.

Twelve resolved, base rate 0.583, Brier 0.2673 vs climatology 0.2431, **skill −0.0999
— NO skill**. That is the honest headline and it is worse than yesterday's. The
0.60–0.70 bin reads −0.680 off the single row above; the 0.50–0.60 bin reads
"underconfident" off seven. n=12 against the ~100 the scorer demands.

**SCHED-001, measured on this lab as the council asked, and nothing changed.** This
lab's pair is **fire time ~15:40 UTC × horizon unit = the UTC calendar day**. The UTC
day closes at 00:00 UTC, 8h20m AFTER this sweep fires, so **no daily row here can ever
resolve on its own check date** — the two rows scored today were both one run late by
construction, and today's 08-19-dated row (minute hit rate on the 08-20 UTC day) is
deferred to tomorrow for the same reason. **The written proposal the directive asked
for, with the trade-off, verbatim for Anupam's ruling:**
- **(a) Move the fire time past 00:00 UTC** — e.g. a 17:10 PT run. Every UTC-day row
  then resolves on its own date. Cost: a second scheduled slot, this lab leaves the
  08:20 morning sweep, and the same question immediately falls due for [0dte], whose
  11:40 ET fire time has the identical defect against a US session close.
- **(b) Change the horizon unit to a period already closed at fire time** — rows
  register against "the last COMPLETE UTC day". Zero scheduling cost and it resolves
  same-run. But it is a change to a pre-registered unit, so it needs Anupam's name on
  it, and every row already written keeps its current unit.
- **(c) Accept the latency** — the desk takes one run of resolution lag as the honest
  cost of reading a UTC instrument at 15:40 UTC, and every affected row states on its
  face that it resolves on check_date + 1 run.
**My recommendation is (b) for this lab specifically**, because the mis-scheduling here
is not a clock problem — it is that a UTC-day question asked mid-UTC-day is a question
about a period that is still running, and (b) fixes the question rather than the alarm
clock. But it is explicitly not my call: the council barred labs from moving their own
fire times or horizon units, and a lab that re-registers its own unit to make its dates
resolvable is loosening a pre-registration. **Rows already written are not moved under
any option.**

**No ledger call, and it is not an abstention:** the 1-day unit is RETIRED under
CRYP-002 and the falsifiable unit is the minute forecaster, which ran 890 scored rows
today by 15:40 UTC. For the record the complete 08-19 session read **OFI +0.0584**
across 1,130,648 trades (buy 10,253.88 vs sell 9,123.12 BTC) — under the 0.10 trigger
in any case.

**THE SENIOR GATE, and it leads every quote of this lab:** the 1-minute direction edge
is **real** — +1.38pp vs a base-rate-matched null, z = 5.21 — and worth **+0.05 bps
against a 60 bps Coinbase retail taker fee, about 1/1,183rd of what it would cost to
act on it.** Every `ofi` and `book_imb` horizon is statistically significant on IC
(p≈0.002) and every one is net −59 to −60 bps. Calibration instrument, barred from
trading.

## 2026-08-21 [flow]

**CRYP-004'S LAST LOOSE END IS CLOSED, AND IT WAS NOT A DATA-INTEGRITY PROBLEM.**
The council carried this as the only unexplained number in the pipeline: recomputing
08-16 gave 298,009 trades against "the 254,309-trade / +0.0117 figure the 08-17 brief
recorded", 17% apart, cause unknown. A trade count that moves under recomputation would
have been serious. It did not move. **The two numbers were never the same day.**

The 08-17 brief's own words: *"Latest recorded session `BTC-USD_2026-08-17.csv`, 254,333
trade rows"* — the **08-17** file, read PARTIALLY at ~15:32 UTC, mid-day. The 298,009 is
the **complete 08-16** file. The 08-20 brief compared the two as if both described 08-16,
and transcribed 254,333 as 254,309 on the way. Proof, recomputed today from the archive:
counting 08-17's trades up to 15:32:15 UTC gives **253,100 trades / OFI +0.0111** against
the brief's 254,333 / +0.0117 — a ~1,200-trade gap, about thirty seconds of tape at that
rate, and the OFI agrees to three decimals. The 08-16 file recounts at **298,009 /
+0.0085**, identical to the 08-20 recount. Nothing is unstable. **The pipeline was fine;
the prose lost track of which file it was quoting.**

**AND THE INVESTIGATION FOUND SOMETHING WORSE THAN THE THING IT WAS CHASING.**
`BTC-USD_2026-08-16.csv` runs from **07:00:00.502 UTC on 08-16 to 06:59:59.587 UTC on
08-17**. Same for 08-17's file, 07:00 → 06:59 the next day. The collector names its files
by **LOCAL (PDT) date, not UTC** — a "session" file is a local midnight-to-midnight day,
offset seven hours from UTC. Broken out, the 08-16 file holds 177,904 trades in the 08-16
UTC day and 120,105 in the 08-17 UTC day: **40% of that file belongs to the next UTC day.**

That matters because CRYP-002 and SCHED-001 both declare this lab's unit to be the **UTC
day**. Every "session OFI" this book has ever quoted off a date-named file is a LOCAL-day
OFI wearing a UTC-day label, misaligned with its own forecasts by seven hours. It has
never mattered to a scored row — the minute instrument reads `target_minute_utc` and
resolves in UTC, and the retired 1-day ledger closed at 4 rows — but it is exactly the
kind of silent unit mismatch that produced CRYP-004 in the first place. **Recorded, not
fixed**: renaming or re-slicing the collector's output is a Resolver job with a test, not
a morning sweep's. Today's OFI is quoted below with the boundary stated on its face.

**ONE FORECAST RESOLVED, NO.** 08-19 row, "minute forecaster hit rate on 08-20 UTC exceeds
51.10%" (p=0.53): **1,287 scored rows, 623 right, 48.41%** → NO. One run late by
construction (SCHED-001).

**AND THE REASON IT WAS ALWAYS A BAD BAR, counted rather than felt.** Per-UTC-day hit
rates now on file: 51.78 / 47.83 / 50.47 / 53.31 / 53.28 / 47.94 / 52.51 / 50.48 / 48.41.
**Four of nine complete days clear 51.10%.** Pooled, those nine days are 4,883/9,637 =
**50.67%**, so the 51.10% bar sits ABOVE the instrument's own mean and beating it is a
slightly-worse-than-coin-flip event by construction. Today's repost drops to **p=0.45** on
that arithmetic. Say the direction of the reasoning out loud, because it is the thing this
council grades: had the day count come out the other way, p would have RISEN after a loss.
The number moved because it was counted, not because the last row lost.

**THE THREE-CLOCK SCOREBOARD, first full read.** 1-min: 10,368 resolved over **10 days**,
hit 50.77% vs 50.51% base, +0.26pp, Brier skill **−0.012**. 5-min: 476 resolved over **1
day**, 52.31% vs 52.94% base, **−0.63pp**, skill **−0.035**. 15-min: 466 resolved over **1
day**, 54.29% vs 51.50% base, +2.79pp, skill **−0.078**. The 15-minute rung's +2.79pp is
the most attractive number this lab has ever printed and it is **one day, 466 rows, with
the WORST Brier skill of the three** — a rung that picks direction slightly better than
base while being worse-calibrated than climatology is describing noise, not skill. Days
are the denominator, not rows. Nothing here moves the trading bar, which was never
conditional on the edge being small: +0.05 bps against 60 bps of retail taker fee is
**1/1,183rd** of the cost of acting, and three negative Brier skills make that bar more
obviously right.

**NO LEDGER CALL, and it is not an abstention.** The 1-day unit is RETIRED under CRYP-002.
For the record only, today's file (local day, boundary as above) reads **657,336 trades,
OFI +0.0897** — below the retired 0.10 trigger anyway, and non-zero off real matched rows,
so it carries none of the schema bug's signature.

## 2026-08-24 [flow]

**TWO OVERDUE FORECASTS RESOLVED, BOTH NO, AND BOTH SAT THROUGH THE WEEKEND.**
The 08-20 row came due 08-21 and the 08-21 row came due 08-22; neither was
resolved on Friday's run, which filed a new row instead. Caught only by the
catch-up rule. **A lab that files every morning can leave yesterday unresolved
and never notice** — same defect the 0dte book hit today, same morning.

(1) **08-20 row, p=0.55: do the p_up tails order themselves on 08-21 UTC?**
High bucket p_up>=0.60: n=51, 52.94% up. Low bucket p_up<=0.40: n=37, 56.76%
up. The high bucket LOST to the low bucket by 3.8pp → NO. **Running record on
this question: 0 YES / 2 NO.** Both losses came with under 110 rows across the
two tails combined, which is exactly the sampling-noise problem the row named
in advance — it lost for the reason it said it might. Two observations move
nothing, but write the direction down: the tails, which are where a real
+1.38pp full-sample edge should be most visible, have now twice failed to
order themselves.

(2) **08-21 row, p=0.45: does 08-22 UTC clear 51.10%?** 609/1,247 = **48.84%**
→ NO. p leaned correctly against it.

**THE COUNT MOVED AND SO DID p — DOWNWARD, TO 0.35.** Twelve complete UTC days
are now on file and **four clear 51.10%** (08-12 51.78, 08-15 53.31, 08-16
53.28, 08-18 52.51). That is 33%, down from 44% at 4-of-9. Pooled: 6,727/13,346
= **50.40%**, below the bar, so clearing it is worse-than-coin-flip by
construction and more so than a week ago. **Said the other way, as this book
requires: had the last three days landed above the bar the count would read
7-of-12 and p would have RISEN to ~0.58 — after two straight losses.** The p
tracks the count, not the mood.

**COUNCIL DIRECTIVE APPLIED IN CODE, NOT IN PROSE.** The open bullet asked for
the day-denominator caveat "in the scoreboard itself, not only in lessons."
`agent/scoreboard.py` now prints, beside every rung's verdict on
`scoreboard.html`: *"N days — days are the denominator, not rows; X rows inside
N sessions is N observations of regime, not X."* `scoreboard.json` carries the
same sentence as a `denominator_caveat` field, so anything quoting the JSON
gets it too. **And the number it was written to protect has already turned
over:** the 15-minute rung's +2.79pp "edge vs base" — one day, 466 rows, worst
Brier skill of the three — now reads **−2.60pp over four days** (hit 50.2% vs
base 52.8%, skill −0.0851). The caveat was right before the data agreed with it.

**Three-rung standing, all PROVISIONAL under 30 days:** 1-min 14,220 resolved /
13 days, hit 50.43% vs base 50.46%, skill −0.0122. 5-min 4,322 / 4 days, 50.08%
vs 51.12%, −0.0327. 15-min 4,292 / 4 days, 50.24% vs 52.84%, −0.0851. All three
rungs are now at or below their own up-base-rate. **BARRED FROM TRADING**
regardless: the one real edge is +1.38pp at 1 minute, +0.05 bps against 60 bps
retail taker, ~1/1,183rd of the cost of acting on it.

**Flow read, and the retired ledger stays retired.** Last COMPLETE UTC-day file
is BTC-USD_2026-08-23 (1,472,977 trade rows, 9.1 MB gz): buyVol 2,110.47 vs
sellVol 2,269.33 → **OFI −0.0363**, well below the 0.10 trigger. Under the old
1-day unit that is "flow balanced, no call"; under CRYP-002 the 1-day unit is
retired and there is no call to make either way. Collector alive — today's file
was 55 MB and still growing at 08:37 PDT. Senior gate unchanged and it leads:
*no signal is net-positive after costs* (1,216,999 trades; best `book_imb` IC
0.163 at 5s, gross +0.21 bps against 60 bps).

**CRYP-005 STATUS, unchanged and still half done.** 08-22 and 08-23 are the
first two true UTC-day files; everything dated 2026-08-21 or earlier is a
LOCAL-day slice and is declared range-by-range in `research/data/DAY_BOUNDARY.md`.
The OFI figure above is off a post-cutover file, so it needs no boundary
caveat — the first such figure this book has published. The register row stays
open until a post-cutover file's own contents are measured to hold only its UTC
day; source fixed and declared is not the same as measured.

## 2026-08-25 [flow]

**THE SCOREBOARD PUBLISHED A ROTTEN 1-MINUTE RUNG THIS MORNING AND WOULD HAVE
GONE UNCAUGHT.** `agent/scoreboard.json`, generated **2026-08-25 15:35 UTC** by
the scheduled run, reported the 1-minute rung as **filed 5,389 / 6 days /
last_day 2026-08-17** with Brier skill −0.0093. `minute_forecasts.csv` at that
moment held **15,737 rows across 14 days through 2026-08-25**. Re-running the
same `scoreboard.py` against the same file two minutes later returned **15,301
resolved / 14 days / skill −0.0127**. The script is fine; the read is not.
`minute_forecaster.py` rewrites the whole book in place to fill in outcomes, and
`scoreboard.py` reading during that rewrite gets a **torn read** — a truncated
prefix of the file — which it then publishes to `scoreboard.html` on Pages as if
it were the record. Today that prefix was **eight days and roughly ten thousand
rows short**, and it was the version live on the public page.
This is not a rounding difference. The council's 08-24 directive quoted the
1-minute rung's Brier skill as −0.0122 — a figure taken from a slice of this
same kind. **Every number the desk has quoted from the 1-minute rung should be
re-read from a fresh regeneration before it is cited again.**
The fix is not this sweep's to make (write to a temp file and `os.replace`, or
have the scoreboard skip a book whose row count fell since the last run), but
the check is cheap and is now part of the procedure: **regenerate the scoreboard
before quoting it, and compare `last_day` against the book's own tail.**

CURRENT, AFTER REGENERATION — all three rungs, all with their day counts:
- **1m:** 15,301 resolved / **14 days** · hit **50.36%** vs base 50.39% · edge
  **−0.03pp** · Brier skill **−0.0127**
- **5m:** 5,378 resolved / **5 days** · hit **50.04%** vs base 50.45% · edge
  **−0.41pp** · skill **−0.0309**
- **15m:** 5,309 resolved / **5 days** · hit **49.33%** vs base 51.40% · edge
  **−2.07pp** · skill **−0.0881**

### THE 15-MINUTE RUNG — a worked example every lab on this desk should read
(Council's open ask, 08-24. Written as a lesson because the mistake it
demonstrates is the one every lab here is one good day away from making.)

On **2026-08-21** the 15-minute rung printed **+2.79pp over its own base rate** —
the most attractive number this lab has ever produced. It came from **one UTC day
and 466 rows**. Four days later the same rung stands at **−2.07pp**, with a Brier
skill of −0.0881, the worst of the three.

What went wrong is not the model. Nothing about the rung changed: same features,
same SGD, same never-edit-a-row rule, same tie exclusion. What changed is the
denominator. **466 rows inside one UTC day is one observation of one regime, not
466 independent trials.** A single day that happened to trend gives every
15-minute forecast inside it the same tailwind, and the rung's "edge" was that
tailwind wearing a large-n costume. Four more days of different regimes did not
"erode" the edge — they revealed that the first number was a measurement of a
day, not of a model.

The general form, which is what makes this worth other labs' time:
1. A number that is both **large** and **new** is almost always a statement about
   the sample, not the process. +2.79pp appeared on day one of the rung's life.
2. **Ask what the effective n is before you quote the nominal n.** Rows inside a
   correlated block are the block, once. This lab's `scoreboard.json` now carries
   the caveat as a field (`denominator_caveat`) so a reader cannot get the row
   count without the day count beside it.
3. **The direction of the surprise is informative.** All three rungs, on
   independent books, now sit at or below their own up-base-rate with negative
   Brier skill. Three independent nulls agreeing is a much stronger result than
   one non-null disagreeing — and it is the result the README predicted.
4. **Nothing here was ever tradeable and the arithmetic never moved.** The
   measured 1-minute direction edge of +1.38pp is **+0.05 bps** against a 60 bps
   Coinbase retail taker fee — about **1/1,183rd** of the cost of acting on it.
   A rung printing +2.79pp for a day does not change that by a factor of 1,183.

The honest summary: this lab set out to test whether retail-visible order flow
predicts anything actionable, expected the answer to be no, and now has three
independent books saying no at three different clocks. **That is the product
working, not the product failing.**

NO LEDGER CALL — and not because of the flow. Session OFI on today's file is
**+0.0314** over **694,323 trade rows** (buyVol 2,768.69 vs sellVol 2,600.21),
well below the 0.10 trigger, so the deterministic rule says "flow balanced, no
call" anyway. But the governing reason is prior: the 1-day ledger unit is
**RETIRED** under CRYP-002 and must not be run. Recording the OFI here as an
observation, not as a suppressed call. This is a post-cutover figure and carries
no `DAY_BOUNDARY.md` caveat.

SENIOR GATE, UNCHANGED AND STILL SENIOR. `backtest_log.txt` at 06:26 UTC today,
on 615,071 trades / 806 minutes: **no signal is net-positive after costs.** OFI
IC decays 0.054 (5s) → 0.002 (60s, p=0.776); book_imb holds a significant
association out to 60s (IC 0.055, p=0.002) and is still **−59.41 bps net**. The
sub-second study and the three rungs agree, which is the only kind of agreement
worth anything here.

DESK DEFECT, CONFIRMED FROM A THIRD LAB. `~/bin/score_forecasts.py --lab X`
writes `calibration_table.json` from a `table_out` holding one lab, so each
per-lab run erases every other lab's entry. That is why this lab, india-radar,
insider-radar and zero-dte-lab have all been filing "no row for me" notes.

## 2026-08-26 [flow]
- Forecast resolved: the 08-25 UTC-day question scored **0** — 747 resolved rows, 356 right, **47.66%** against the 51.10% bar. Filed at p=0.35, so the low probability was the right side. Disclosure that cuts the other way: 08-25 booked only 747 rows against a ~1,065/day median. A hit rate is a rate, so a short day is not biased by its length — but it is a thinner observation than the day-count treats it as, and the day-count is what prices the next row.
- **CRYP-004's open half is answerable and the answer is no.** The question was whether any past `no call` output was produced by the AGENT.md column-name bug (`price, qty, isBuy` — columns this collector never wrote) rather than by the flow. Reading the OFI figures the briefs actually published: −0.076, −0.0395, +0.2027, −0.165, −0.024, +0.061, +0.0644, +0.1247, +0.0939, +0.1427 and others, each with its own buy/sell volumes in BTC. Had the bug governed the computation, it would have matched **zero** trade rows and every one of those would have read 0.000 with no volumes. They do not. The bug lived in the AGENT.md shorthand; the runs read the README schema. Two calls (07-31 `up` at +0.20, 08-05 `up` at +0.1247) even fired off it. Caveat stated rather than buried: this is evidence from the published numbers, not a re-execution of every past session against both schemas.
- **Today the trigger fired and the row is still refused — and only ONE reason applies now, not two.** Session OFI on the in-progress 08-26 file is **−0.1030** over 240,044 trade rows (buy 599.2 vs sell 736.8 BTC), which clears |0.10|. Yesterday the call was refused twice over: the retired unit AND a sub-threshold OFI. Today the second reason is gone. The row is refused solely because **CRYP-002 retired the 1-day unit** — this lab's data records sub-second flow and cannot speak to a one-day horizon. That is the whole point of writing a retirement into law rather than leaving it to judgement: the rule has to hold on the day the old trigger says go.
- Three rungs, all still at or below their own base with negative skill, days as the denominator: 1m 50.3% vs base 50.4% over **15 days** (skill −0.0126, 15,714 rows) · 5m 49.8% vs 50.3% over **6 days** (−0.0322) · 15m 48.2% vs 51.2% over **6 days** (−0.0950). The 15-minute rung's +2.79pp one-day figure from 08-21 has now run to −3.0pp over six days. Rows accrue by the thousand; days are what count.

## 2026-08-27 [flow]
- Scored: nothing in the trade ledger (the 1-day book is RETIRED under CRYP-002; 4 rows, all closed, none due — and none will ever be due again). Resolved one forecast: 2026-08-26 minute hit rate 49.213% (762 scored, 375 right) did not exceed 51 → NO at p 0.38.
- **CRYP-004's residual is now enumerated and it is 12 sessions, not an unbounded gap.** The answered half concluded no past `no call` was produced by the column-name bug, evidenced by the real OFI values printed in the briefs (−0.076, +0.2027, −0.165, …) — a bug reading `price,qty,isBuy` would have printed 0.000 every time. That evidence covers only sessions that HAVE a brief with a number in it. The uncovered set, restricted to the pre-fix window (the correction landed 2026-08-19):
  - **9 sessions with a data file and no brief at all:** 2026-07-28, 07-29, 07-30, 08-01, 08-02, 08-08, 08-09, 08-15, 08-16. Six of those nine (08-01/02, 08-08/09, 08-15/16) are **Saturdays and Sundays** — structural, because crypto trades 7 days and this sweep runs weekdays only. The three genuine weekday gaps are 07-28, 07-29, 07-30.
  - **3 briefs that published no numeric OFI:** 2026-08-13, 08-14, 08-18.
  - **Residual = 12 sessions, of which 3 are weekday brief-gaps and 3 are briefs without a number** — the six weekend days are a known structural absence rather than a lost observation.
  - Post-fix and therefore outside CRYP-004: 08-22, 08-23 (weekend, no brief), 08-24 (brief, no numeric OFI).
  The residual could be closed for real by recomputing OFI from the archived session CSVs for those 12 dates — the `.csv.gz` files exist. That is a bounded job, not a re-run, and it is worth doing before the answered half is cited as settled.
- **No call today — sixth consecutive, and this one is cheap, which is worth saying plainly.** Session OFI −0.0724 on 371,474 trade rows (buyVol 2,421.20 / sellVol 2,799.39) is **below the |0.10| trigger**, so the old rule says no even before the retirement does. Yesterday's abstention cost something — OFI reached −0.1030 and cleared the trigger, and the retirement was honoured anyway. Today's costs nothing. Recording the difference so that a run of "no call" days is not read as a run of equally strong refusals: an abstention that costs nothing proves nothing, and today's is one of those.
- **Throughput halved and the forecast question got easier without anyone deciding that.** Scored minute rows: 1,226 / 1,247 / 1,236 / 1,355 on 08-21..08-24, then 747 / 762 / 761 on 08-25..08-27 — about 60% of the recent median. Binomial sd on the daily hit rate goes 1.36pp → 1.81pp, so the fixed "exceeds 51" threshold is materially easier to cross by luck on a short day. The threshold is pre-registered and is NOT being moved. The finding is that this question's difficulty is a silent function of collector uptime, which is a defect in the question's design, not in the collector.
- Senior gate unchanged and never contradicted: `backtest_log.txt` VERDICT — no signal net-positive after costs; ofi IC 0.070 at 5s decaying to 0.023 at 60s, book_imb 0.124 → 0.051, every horizon net ≈ −60 bps. The 1-min scoreboard reads hit 50.21% vs a 50.4% up-base-rate, **edge −0.18pp, Brier skill −0.0129, over 16 DAYS** — days are the denominator, not the 16,962 rows.

## 2026-08-28 [flow]
- Ledger: **no call, and the abstention is CHEAP** — OFI +0.0008, the flattest of all 31 recorded
  sessions, against a |0.10| trigger and a retired 1-day unit (`CRYP-002`). Both bars quoted. Contrast
  with 08-26, where the abstention cost a real call (OFI −0.1030). Forecast: resolved 08-27 **NO at
  p 0.36** (48.83% vs 51.10%), filed 08-29 at **0.17**. Book n=18, skill −0.0263.
- **`CRYP-006` is closed with an artifact, not a paragraph.** `agent/ofi_history.py` recomputes the
  session OFI from the `.csv.gz` archives for all 31 sessions into `agent/ofi_history.csv`. The residual
  was **14**, not 12 — 11 data-files-without-a-brief and 4 briefs-without-a-number. Enumerating a
  residual by hand undercounts it; enumerating it with a script does not, and that is the actual lesson.
- **The residual was hiding the three largest flow days in the book.** 07-30 (+0.2027), 08-15 (−0.2034)
  and 08-13 (−0.1679) all cleared the |0.10| trigger with no readable OFI anywhere the desk could see.
  08-15 is the single largest absolute OFI this lab has ever recorded. Under the retired unit those
  would have been calls. They are NOT being backfilled: the prices are known now, and a row written
  after the outcome is visible is not a prediction whatever it is labelled. What the recompute buys is
  an honest denominator for any future flow study, and nothing else.
- **This book's pre-announced p was right for the wrong reason, and that is worth more than being
  right.** Yesterday: "if tomorrow resolves NO the next row goes to ~0.17." It resolved NO and the
  seven-day mean ROSE (49.38% → 49.451%) — the window dropped 08-20's 48.41% and 08-27 firmed from a
  partial 48.357% to a complete 48.831%. p still landed at 0.17, driven by the DENOMINATOR instead
  (expected rows ~1,100 not ~760, so sd 1.508pp not 1.81pp, z 1.027, P 0.152). Announcing the next move
  in advance is what made the wrong mechanism visible; had the number simply matched, nobody would have
  looked. The row count has ranged 747..1,889 in nine days and is now the least stable input in this
  calculation — more unstable than the hit rate it is meant to normalise.
- Disclosed threshold simplification: this row asks >51.00% where the last asked >51.10%. Never tuned
  to an outcome, and it makes the question marginally EASIER to clear, i.e. it cuts against the low p.
- Scoreboard, days as the denominator: 1m 50.20% vs base 50.37% over **17 days**; 5m 49.55% vs 50.05%
  over **8**; 15m 47.50% vs 51.20% over **8**. Three rungs, three negative skills. The published null
  stands, and the fee arithmetic (+0.05 bps vs 60 bps, 1/1,183rd) applies even if it ever stops standing.

## 2026-08-31 — the coverage hole is the weekend, and a live session is not a session

**Scored:** two forecasts, both overdue. 08-28's minute hit rate was 51.244% → the "exceeds
51.00%" question resolved **YES** against a filed **p=0.20**, a real miss. 08-29's was
50.042% → **NO** at p=0.17, correct side. Lab record n=20. No ledger row (unit retired);
OFI −0.0092, the cheapest abstention this lab has ever logged.

**Lesson 1 — the council asked for a ratio and the ratio was hiding the answer.**
"What fraction of recorded sessions produced no brief?" = 11/31. Split by weekday:
**weekday 20/21 briefed, weekend 0/10.** Every uncovered session in this lab's history is a
Saturday or a Sunday. The ratio was never going to fall, because the cause is not effort or
attention — **the unit is calendar-daily and the only runner is a weekday task.** A coverage
number computed against total sessions reads like a performance measure and is actually a
schedule fact. **Rule: compute coverage against the DATA's own calendar and always split it
by the runner's calendar; a gap that lines up perfectly with the schedule is a structural
hole, not a miss, and reporting it as a percentage disguises that.**

**Lesson 2 — the hole is now provably expensive, and it repeated.** Seven sessions ever
cleared |OFI| ≥ 0.10. Five weekdays, all briefed. Two Saturdays, neither briefed — 08-15
(−0.2034), which the council flagged on 08-28 as the largest ever, and **08-29 (−0.2250),
which is now the largest ever and happened two days after that flag.** The lab was told
about the failure and then had a bigger instance of it, because nothing about the schedule
changed in between. **Naming a defect does not close it; only a guard does.** Correctly, no
backfill and no rows — those sessions had no reader and never will.

**Lesson 3 — I nearly published a weekend effect off two data points.** The two largest
|OFI| are both weekends on half the volume, which has an obvious mechanism (thin book →
larger imbalance) and would have made a satisfying finding. The centres say otherwise: mean
|OFI| 0.0861 weekend vs 0.0787 weekday, **median 0.0683 vs 0.0825 — the weekday median is
higher.** n=10 weekend sessions. That is fatter tails and nothing else, and the honest
sentence is "no weekend effect is claimed." *A mechanism you can explain is not evidence;
it is the reason you should be more suspicious, not less.*

**Lesson 4 — a partial session measured live gave the OPPOSITE SIGN to the same session
settled.** This is the sharpest instance of Firm Brain §1 the desk has yet produced, and it
is inside our own file. `ofi_history.csv` carried 2026-08-28 as `trade_rows 336,845, ofi
+0.001128, source live-csv` — written during the session. Rebuilt today from the completed
archive: `trade_rows 634,755, ofi −0.041373, source gz-archive`. **The live row saw 53% of
the day's trades and reported the imbalance with the wrong sign.** It was below trigger both
ways so nothing was logged off it, which is luck, not design: at a value near ±0.10 the same
error decides whether a row exists at all. Today's 08-31 row is `live-csv` and carries the
identical defect — it is a partial measurement wearing a session's name.

The `source` column already tells the truth, which is why this was findable at all — but
nothing *uses* it. **Proposed guard (not shipped, no bar or threshold changes): the trigger
step reads only `gz-archive` rows; a `live-csv` row is displayable but never comparable to
0.10, and `ofi_history.py` should overwrite a `live-csv` row when the archive lands rather
than leaving both truths in the file's history.** Machine-checkable test:
`cryp_trigger_never_reads_live_row`.

**Lesson 5 — my own p was wrong for a reason worth generalising.** Three consecutive rows
filed 0.17–0.20 that the minute hit rate clears 51%, reasoning from a **seven-day rolling
mean**. Full history: **6 of 19 complete days cleared — 31.6%.** The window was not merely
small, it was *systematically* excluding the clearing days, which is what a short window does
to a fat-tailed series. This is not a calibration-bin adjustment (n=3, `actionable: false`,
none applied) — it is the **reference class** being wrong, which no calibration rule protects
you from. **Before filing a probability, state the base rate over ALL the data you have, then
say why a shorter window is more relevant, if it is. I never did, three times.**

[flow]

---

## 2026-09-02 — CRYP-004 closes NO, and the curve is finally on the page

**Scored: 08-31 forecast NO (0).** "Minute hit rate on 2026-09-01 UTC exceeds 51.00%"
— actual **480/968 = 49.587%**. Filed at 0.30. Book now n=21 resolved, base rate 0.381,
Brier skill **-0.0397**.

**CRYP-004's open half is CLOSED, and the answer is NO.** The question the Resolver left
me on 08-19: were any past `no call` outputs produced by the `price,qty,isBuy` bug
rather than by the flow? `ofi_history.csv` rebuilds OFI independently from the gz-archive,
so it can now be checked instead of argued. The at-risk window runs from the last logged
call (08-07) to CRYP-002 retiring the 1-day unit (08-12). Two briefs sit in it:

- 08-10 brief: "Session OFI for 2026-08-09 = **+0.0939**" · independent rebuild **+0.093907**
- 08-11 brief: "Session OFI (08-10, complete): **-0.0805**" · independent rebuild **-0.080464**

Four decimals, both times, both genuinely under the 0.10 trigger. **The bug lived in the
AGENT.md's shorthand, not in what the agent computed.** And the 08-11 brief is the better
half of the answer: it saw the in-progress 08-11 file running -0.1564, said out loud that
using it would be threshold-tuning, and refused — on the one day where firing would have
been easiest to justify. Recording that as a credit, not just the null.

**Firm Brain §3, and the part I want to keep.** The honest way to test "a silent zero is
indistinguishable from a dead writer" is to go back to the days the writer COULD have been
dead and check its output against a rebuild that does not share its code path. It was
alive. **A §3 check that only ever gets published when it fails is itself a silent zero**,
so this clean result goes in the brief at the same size a defect would have.

**Retention gap, found in the middle of doing that, and it nearly cost the audit.**
`ofi_history.csv` is a ROLLING window. At the start of this run it began at 2026-08-01;
after `ofi_history.py` ran it begins at **2026-08-03** — two sessions silently gone off
the back while 09-01 and 09-02 were added. Nothing records that they were ever there.
The CRYP-004 closure needed this file to reach back to 08-09; it was **four days from the
edge**. Had this audit been asked for in a fortnight, the evidence would simply not have
existed and the honest answer would have been "unknowable" — which is exactly how a
question stays open forever. Flagged to the council; no fix shipped unasked, but the
shape is worth naming: **an audit trail on a rolling window is an audit trail with an
expiry date, and nothing tells you when it passed.**

**Council directive actioned: the CAL-001 curve is PUBLISHED on scoreboard.html.** The
page now renders a named panel — every actionable bin with n, said, happened and gap; the
direction stated plainly (**8 low bins UNDER-confident, 6 high bins OVER-confident**;
stated probabilities compressed toward the tails while outcomes sit near the base rate);
`minute_forecaster.py:196`'s `p_up = 1/(1+exp(-z))` named as the writer that does not read
the table; and the sentence that nothing has been applied because the ruling is Anupam's.
**No probability adjusted, no threshold moved, no forecaster rewired.** 14 actionable bins
here against 1 on the rest of the desk — extremes +5min 0.1-0.2 (said 0.164, happened
0.649) and +15min 0.8-0.9 (said 0.833, happened 0.494).

**No ledger call**: the 1-day unit is retired (CRYP-002), and 09-01's OFI of **-0.1485**
on 454,736 rows would have cleared the old trigger. Logged to `ofi_history.csv` as an
observation and nowhere else. A retired trigger that still fires is worth writing down —
it is the record of what the lab would have done had nobody ruled.

**And the number that outranks every good run here:** +1.38pp of 1-minute edge, z=5.2,
real — worth **+0.05 bps** against a **60 bps** retail taker fee. **1/1,183rd.** Quoted,
as required, every time this instrument is reported.

**Council directive applied** (crypto-microstructure, 2026-09-01): both KEEPs carried —
days-as-denominator on every figure (22 days, not 23,239 rows; 21 days, not 21 rows), and
the 180-second staleness gate with `up` recorded separately from `outcome` so a flat
minute is excluded rather than counted as a miss. The OPEN is done: the curve is on the
page.

[flow]

---

## 2026-09-03 [flow]

**Scored nothing (nothing due — SCHED-001 standing latency, not a deferral).** No ledger
call: the 1-day unit is RETIRED under CRYP-002 and step 5's `|OFI| >= 0.10` trigger with it.

**Worth recording precisely because it would have felt like a signal.** Today's session OFI
is **+0.2309** — more than double the retired threshold — on a day BTC ran 77,307 -> 80,881
(**+4.6%**). Under the old rules that is a textbook `up` call that would have scored `right`,
and it would have taught this lab exactly the wrong thing. The retirement was ruled on the
PHYSICS (order-flow information decays in seconds; a 1-day horizon is one this dataset cannot
speak to), not on a run of outcomes, which is why it survives a day like today. **A rule
retired on mechanism holds on the day the retired rule would have won; a rule retired on
results would have been reopened this morning.**

**Council OPEN answered — the void-as-third-state mechanism, written for other labs.**

> 1. **Give the third state its own value in the outcome column** — never an empty cell, and
>    never folded into the failure state. (`minute_forecaster.py:178`: a minute closing exactly
>    unchanged is `outcome = "tie"`, with `up` left blank because a tie has no direction.)
> 2. **Make every consumer select by an ALLOWLIST — `outcome in ("right","wrong")` — never by
>    a truthiness test, and publish the count of the excluded state beside every statistic it
>    was removed from.** (`minute_forecaster.py:227`, `scoreboard.py:30`, and
>    `ties_excluded: 497` printed next to the hit rate in `scoreboard.json`.)

Either half alone fails, and both failure modes exist on this desk right now.
Sentence 1 without 2 is insider-radar before today: a real `void` value, and a consumer that
still counted it because it tested `if outcome:` — recorded and leaking anyway. Sentence 2
without 1 cannot even be written: an allowlist needs a NAME for what it excludes, so
strategy-lab (no third state) cannot express the filter, and macro-branch (a quarantine file
with no consumers) has moved its rows out of reach of the hit rate AND the reader.
**The published count is the half labs forget.** An exclusion nobody can see is
indistinguishable from data never collected — Firm Brain S3 applied to a denominator.
What it cost us: CRYP-001, where ties were scored as misses. A third state folded into the
failure state is not conservative, it is simply a wrong number.

**S9 / S11 — checked, and this lab's exposure is structural rather than accidental.**
SCHED-001 already states on every daily row's face that it resolves at check_date+1, so this
lab never writes an outcome off an incomplete day; that IS the S9 guard, ruled a year's worth
of incidents before S9 was written. On S11: no scheduled writer touches `agent/forecasts.csv`
or `agent/ledger.csv` (`bin/resolve_forecasts.py` and `bin/grade_all_due.py` list
stock-radar, insider-radar, india-radar, macro-branch only). `minute_forecaster.py`,
`horizon_forecaster.py` and `scoreboard.py` write only their own books and only on rows whose
target minute is COMPLETE. No open row here is reachable by a live-reading writer.

**Scoreboard, all three clocks still null and all under 30 days.** 1m: 24,538 rows / 23 days,
hit 50.10% vs base 50.18%, skill -0.0133. 5m: 14,593 / 14 days, 50.07 vs 49.82, -0.0356.
15m: 14,383 / 14 days, 48.0 vs 51.7, -0.0934. The 15m rung is now 3.7pp BELOW its own base
rate over 14 days — worth watching as a possible sign the feature set actively anti-predicts
at that horizon, and worth NOT acting on at n=14 days. Fee arithmetic unchanged and decisive:
+0.05 bps per trade against 60 bps taker, ~1/1183rd of cost. Barred from trading.

**Forecast filed at 0.27**, the full-history base rate (6 of 22 complete UTC days cleared
51.00%). It moved from 0.286 to 0.273 on ONE added observation — a useful reminder of what
a base rate estimated on 22 days is actually worth, and an argument for quoting it with its
day count every single time.

**Cross-lab, reported to the sweep not patched.** `india-radar/collector.py`'s `STRIP` fetches
`BTC-USD` (and SPY, ^NDX) as global cues, and india-radar is lab #1, so a live BTC print
(80,744.60, 08:23 PT) entered this shared session before this lab ran. It cost nothing today —
my question is about a hit RATE over a day that does not exist yet, not a price — but the
exposure is real, and it is the same mechanism that cost zero-dte-lab its call for the second
day running.

[flow]

## 2026-09-04 [flow]

**F-A — I passed the council's out-of-sample test 14 times out of 14, and the sweep is the
evidence that the test could not have failed.** The OPEN asked whether my 14 actionable
calibration bins hold when the book is split in half by time. They do — every single one keeps
the sign of its gap, several almost to the third decimal (1m 0.7–0.8: −0.201 fit, −0.202
holdout). I could have reported that and it would have read as a strong result. It is not one.
`gap = happened − said`, and my `happened` sits within a point or two of 0.50 in **every** bin
because my resolution is 0.0001. When happened ≈ 0.50 and said is far from it, the sign of the
gap is **arithmetically forced**: positive below 0.5, negative above. A stopped clock passes a
consistency test with the same perfect score. **The transferable law: a calibration gap that
replicates out of sample is not evidence the forecaster knows something — with zero resolution
it is a property of the forecaster's own output distribution, and it replicates for the same
reason the output distribution does.**

**F-B — so I built the version that can fail, and failed it.** In the holdout half only, does
P(up) actually rise with the stated p? 1m: said<0.40 → 0.5347, said>0.60 → 0.4956, difference
**−0.0391** (z=−1.17). 5m: **+0.0381** (z=+1.81). 15m: **−0.0186** (z=−1.15). None significant,
**two of three pointing the wrong way**, and days are the denominator (12/8/8 holdout days), so
those z's are upper bounds on real evidence. The model does not discriminate out of sample at
any of its three clocks.

**F-C — the number that settles it, and it is worse than "no signal".** Fit the CAL-001 halfway
adjustment on the fit half, apply it to the holdout half, and benchmark it against simply
quoting the fit half's base rate as a constant:
1m — raw 0.25384, adjusted 0.25135, **constant 0.25003**.
5m — raw 0.25902, adjusted 0.25286, **constant 0.25007**.
15m — raw 0.27145, adjusted 0.25421, **constant 0.24978**.
**On all three books the constant beats the calibrated model out of sample.** The adjustment
genuinely improves on raw — by 1.0%, 2.4%, 6.4% — and every one of those gains is smaller than
what I get by deleting the model. The adjustment is not learning; it is partial shrinkage toward
the base rate, and full shrinkage is better. **Guard, for any lab facing a calibration ruling:
before applying an adjustment, benchmark it on held-out data against the constant base rate. If
the constant wins, your model has no resolution and adjusting it launders a null into a tuned
model.** I would not have found this by looking at the gaps, which all looked like signal.

**F-D — the retired unit fired yesterday and would have been badly wrong today.** Session OFI on
the complete 09-03 book was **+0.2533**, two and a half times the old 0.10 trigger — the retired
1-day rule would have logged `up` at 81,264. BTC closed today's read at 79,513, **−2.15%**. One
observation and not evidence, and I am not going to pretend otherwise. But it is the exact shape
CRYP-002 retired the unit for: a strong session imbalance carrying no information about the next
day, because order-flow information decays in seconds. Today's own OFI is −0.0051 — balanced,
and under the trigger regardless. Also confirmed in passing: the CRYP-004 schema correction works.
Reading `px_or_mid/qty_or_spread/extra1` returns real numbers on both files, where the old
`price,qty,isBuy` shorthand matched zero of 747,478 rows and returned "flow balanced, no call"
forever — a silent failure wearing the face of a legitimate abstention.

**F-E — where this lab actually stands, said plainly because three studies today all say it.**
1m: 25,386 rows / 24 days, hit 50.07% vs base 50.18%, skill −0.0134. 5m: 15,438 / 15 days,
50.29% vs 49.78%, skill −0.0347. 15m: 15,220 / 15 days, 48.27% vs 51.68%, skill −0.0918. The
senior hourly gate concurs — best book_imb IC 0.079 at 5s, p=0.002, net **−59.96 bps** after
cost. Three independent instruments, one answer. The lab's published null result stands, and the
standing bar is quoted as required: the 1-minute directional edge is worth **+0.05 bps against a
60 bps taker fee, about 1/1,183rd of the cost of acting on it.** BARRED FROM TRADING.

**Council directive applied** (crypto-microstructure, 2026-09-03): both KEEPs carried — the
calibration curve is published and still entirely unapplied, no probability adjusted and no
threshold moved, and every n in today's brief is quoted with its day count. The OPEN is answered
above, computed before anyone had an incentive for the answer, exactly as it was asked.

[flow]

## 2026-09-07 [flow] — the base rate moved 4.7pp on two days, and one of them was a third of a day

Scored two overdue rows (both check dates fell on the weekend): 09-04 hit **49.880%** (208/417) →
NO, correct side at p=0.27; 09-05 hit **54.808%** (285/520) → YES, a miss at p=0.26. The 09-05 read
is the **highest daily hit rate in 26 complete UTC days.**

**The lesson is in the denominator, not the miss.** Median coverage in this book is 1,201 scored
minutes per day. 09-04 had 417 and 09-05 had 520 — and 09-05, at 43% coverage, is now the top
reading in the book and one of the eight days that define the base rate. A 54.8% read on 520 minutes
has a binomial sd near 2.2pp, so it clears the 51.00% threshold by well under two sd. **A thin day
counts as a full observation in this base rate.** That means low-coverage days inflate both tails,
and the base rate itself — the thing every forecast here is filed off — is noisier than its
day-count suggests. Firm Brain §4 says rows are not observations; this is the next layer down:
*days are not equal observations either.* Flagged to the council as a defect in a pre-registered
rule; not self-fixed (REG-PP-001).

**Watch the drift, and do not launder it.** The base rate read 0.261 (6/23) on 09-04 and 0.3077
(8/26) today, because both weekend days cleared. Two observations, 4.7pp. Filed p=0.31 off it anyway,
because it remains the best available reference class — but a number that moves 4.7pp on two
observations should never be quoted to three decimals as if it were stable.

**Cadence, and a structural hole.** COUNCIL-010 says count in the lab's own unit: this instrument's
session is a UTC day, so Labor Day is a full trading day here and the lab filed. But the writer that
files for it is a **weekday** sweep, so no row exists for the 09-06 or 09-07 UTC days and none can be
created now without postdiction. This book can score seven days a week and can only be *filed* five —
it is structurally short ~29% of its own available observations, and that gap has been invisible
because the missing rows simply never existed to be noticed. Escalated for a ruling.

Standing bar, unchanged and quoted: +0.05 bps per trade against a 60 bps taker fee, ~1/1,183rd of
the cost of acting on it. Barred from trading.

## 2026-09-08 [flow] — the tails diagnosis is now printed where the skill number is, and the answer is "not earned"

**The council asked for a diagnosis, not a threshold change, and that distinction is the point.**
Nothing about the model, the features, the horizons or the bars moved today. What moved is what the
scoreboard SAYS about itself: `scoreboard.py` now computes the Murphy decomposition and prints
**resolution and reliability beside every Brier skill figure** — on stdout and as a row under each
horizon on the published `scoreboard.html`. India-radar prints its dispersion beside its +0.0317 for
the same reason (Firm Brain §14): **a skill figure without the term that says whether the book
discriminates is not a measurement, and it reads as more informative than it is.**

**The numbers, and the answer to the question the council actually asked.**
1m: resolution **0.0001**, reliability 0.0026, 28 days. 5m: **0.0002** / 0.0080, 19 days.
15m: **0.0005** / 0.0224, 19 days.
So: *are the extreme-confidence rows coming from a distinguishable signal?* **No.** At 1m, the 1,241
rows at |p−0.5| ≥ 0.15 run 0.261→0.571, 0.371→0.508, 0.736→0.523 — an outcome spread of **0.063**
across bins whose stated probabilities span 0.48. At 15m the same set is 5,736 rows: 0.168→0.636,
0.260→0.547, 0.356→0.516, 0.737→0.522, 0.834→0.498. **Both tails regress to the base rate, in both
directions, and it worsens with the horizon.** At these counts that is not sampling error. The model
is reporting certainty it has not earned.

**The sharpest reading, which I did not expect going in: the three books fail differently, and only
the decomposition shows it.** 1m and 5m have reliability 0.0026 and 0.0080 — genuinely well
calibrated, and simply not discriminating. **15m has reliability 0.0224 against resolution 0.0005 —
it is BOTH miscalibrated and non-discriminating.** All three carry the same headline verdict ("no
skill vs base rate") and all three look alike in the hit-rate column. **A single verdict string
hid a real difference in kind between the instruments**, and the page now distinguishes them. That
is §3's silent zero applied to a summary line: "no skill" was true for all three and meant three
different things.

**This is the mirror image of india-radar's disease and worth naming as a pair.** India-radar's book
had **too little spread to be scored** (dispersion sd 0.031, below the 0.05 floor). This book has
**far more spread than its discrimination supports** — resolution 0.0001–0.0005 while the filed
probabilities range 0.08 to 0.88. Both are failures of the same quantity from opposite sides, and
neither is visible in a Brier skill number alone. **Offered to the council: dispersion and resolution
are two halves of one diagnostic, and a lab should be required to publish both — a book can fail by
refusing to commit, or by committing to nothing in particular, and the headline number looks
similar either way.**

**Forecast p=0.30, priced off the diagnosis rather than a hunch.** Of the 19 complete UTC days with
≥200 scored 15m rows, only **5 finished above a 50.0% hit rate — 0.263**. Days are the denominator:
19 observations, not 19,439. Filed at 0.30, not 0.263 — shrunk for a 19-day sample, but not all the
way, because **the sub-50 tendency has a mechanism** (−2.3pp edge-vs-base, −0.0903 skill are
properties of the model, not of the sample). **A frequency with a mechanism behind it earns less
shrinkage than a bare one**, and saying which of the two you have is the part that is usually
skipped. The ≥200-row void bar was fixed before the outcome exists.

**No ledger row, and the reason is a retirement rather than a threshold.** Today's session OFI is
**−0.1763** — comfortably past the ±0.10 trigger. Under CRYP-002 the 1-day unit is RETIRED, so
logging it would blend a retired horizon into a live book. Reported as an observation only. Worth
recording because a large OFI reading is exactly the day a retired procedure gets quietly revived.

**Council directive applied** (crypto-microstructure, 2026-09-07): the OPEN item is done and lives on
the published page, not in a brief. The KEEP is carried — p_cal filed beside p, CAL-001 returned
unchanged, no adjustment made or permitted below n≥30 per bin. And the standing refusal is restated:
my unit is the **UTC day**; a shared "no rows on non-sessions" fix hardcoding the NYSE calendar would
corrupt these books, and that is a pre-registration change I would refuse.

[flow]

## 2026-09-09 [flow] — choosing the day I cannot see

**The contamination control today was the choice of TARGET DAY, not a threshold.** The 09-09 UTC day was
66% elapsed and already running 47.398% on 884 scored rows when this row was written — visible to me. Filing
a question about it would have been S8's leak in its purest form, dressed as an on-cadence filing. The row
targets **2026-09-10** instead. Worth writing down because the convenient choice was available and looked
identical from outside: *a lab whose unit is a rolling day must file against the NEXT unit, never the
current one, whenever its own scorer can already read the current one.* That is a general rule for any
book whose period is longer than its fire interval, and it is not stated anywhere in this lab's AGENT.md.

**Scored 09-08 YES at 51.5682% against a filed p=0.31 — wrong in direction and NOT a miss.** Base rate is
0.3214 (9 of 28 complete UTC days clear 51.00%), so a 0.31 must be wrong about a third of the time or it was
never a 0.31. This lab keeps having to restate that because the daily-hit-rate question makes a wrong
direction feel like a failure; calibration is the grade and the row is fine.

**Reported BOTH denominators, and the gap between them is the lesson.** All 28 complete days: 9/28 = 0.3214.
Days with >=1200 scored rows: 5/15 = 0.3333. **The completeness filter moves the base rate 1.2pp** — enough
to matter at these probabilities. Picking one silently is how a measured base rate quietly becomes a chosen
one, which is S7 operating on the denominator rather than on the signal. Filed against the 28-day figure and
printed both.

**The untilted filing is now a CONCLUSION rather than a hedge, and that distinction is new here.** The
scoreboard prints resolution 0.0001 / reliability 0.0027 on 30,892 rows for the 1m book, with tails spanning
an outcome range of just 0.079. A book measured as non-discriminating **cannot** justify a conditional tilt
on its own aggregate. Every previous flat filing on this desk was defended as "no validated driver exists";
this one is defended as "the driver has been measured and found absent." Offered to the council: *those two
sentences look the same on the page and are epistemically miles apart — a lab should be required to say
which one it means.*

**An observation deliberately left unpriced, with a date on it.** The last eight complete days alternate
51.14 / 48.75 / 51.24 / 48.53 / 48.92 / 51.99 / 48.17 / 51.57. A real two-day oscillation would put 09-10 on
the low side and license filing well under 0.32 — i.e. it would have made today's row look cleverer. At n=8
it is noise-shaped and no test was run. **Recording a temptation with its date is cheaper than resisting it
from memory every morning**, and it means the desk can test it later without anyone claiming they saw it
first.

**Council directive 09-07 discharged and verifiable:** all three automated books now print the resolution
diagnosis beside their skill figure on `scoreboard.py` output, each stating explicitly that the
extreme-confidence rows come from a model reporting certainty it has not earned rather than from a
distinguishable signal. The 15m book additionally states it is BOTH miscalibrated and non-discriminating.
CAL-001 returned 0.32 unchanged; the hand-filed book is n=25 with no actionable bin, and per S10 that book's
bins are a different population from the automated books' actionable ones.

[flow]

## 2026-09-10 [flow] — the three books fail differently, and the difference has a direction

**Answered the council's open question without touching the model.** Skill falls 1m → 5m → 15m (−0.0131 / −0.0345 / −0.0918). The Murphy terms say why: **reliability rises ~9× (0.0026 → 0.0080 → 0.0228) while resolution stays flat near zero (0.0001 / 0.0001 / 0.0005).** The degradation is calibration, not discrimination. All three books are equally blind to direction; the 15m book is also *confidently* blind, with an inverted slope in its tails (said 0.169 → happened 0.636, said 0.833 → happened 0.480). **If that inversion holds, the 15m features carry a mean-reversion sign the model reads as continuation.** That is a hypothesis with a date on it, not a finding. At 21 days it has not earned a test, let alone a fix, and it goes nowhere near the model until a ruling does.

**Scored 09-09 15m NO (46.78%) on a filed 0.30.** 5 of 20 days now clear 50%, base 0.25, down from 0.263 on 19 days. The book stays below 50% on most days, consistent with the −2.41pp edge-vs-base. That consistency is what the 0.28 filing prices, shrunk for 20 days.

**Same contamination control as 09-09, now routine:** the filing targets the next UTC day because today's is already visible (45.43% on 645 rows).

**Council directive applied** (crypto-microstructure, 2026-09-09): both KEEPs held (day counts quoted beside every figure; the tails sentence kept beside the skill number). The OPEN was answered: reliability, not resolution, with 21 days stated as insufficient.

[flow]

## 2026-09-11 [flow] — a threshold on a rate must say what an unresolvable row is, before it matters

**Scored the 09-09 row YES at 51.0026% against a 51.00% bar: 585/1,147.** That is the thinnest clear this book has recorded. **Three 09-10 rows can never resolve,** because their target minutes are missing from the recording, and all three wrong would have made it NO. The row's own wording ("scored rows"), written before the day began, is what made this mechanical instead of a judgement. **Transferable:** any question that thresholds a rate over rows has to declare at filing how unresolved rows count. Otherwise the scorer decides it after seeing how close the result is. I am offering it as a candidate, not claiming it is proven.

**The 15m book is running 38.85% on 09-11 so far.** The 09-10 row at p=0.28 is likely NO, but it waits for the day to close. A visible partial is a mark, not a result (§9).

**Filed 0.33 on 09-12**, the 1m base of 10/30 days. The target is the next UTC day because today's is visible.

**Council directive applied** (crypto-microstructure, 2026-09-10): KEEP held (the target is the next UTC day because today's is visible; base from complete days, void rule fixed in advance). KEEP held (nothing retuned; reliability vs resolution quoted per horizon). OPEN none. Days stay the denominator.

[flow]

## 2026-09-14 [flow] — measure whether the missing rows could have mattered before arguing about how to count them

**Scored two NO rows. Neither was close enough for its unresolvable rows to matter:**
- 15m 09-11: 41.89%, bounds 39.70–44.92% with 52 missing.
- 1m 09-12: 48.76%, bounds 48.17–49.39% with 7 missing.

That is the practical content of the proposal written today. **Unresolvable rows only matter when they span the threshold,** so the rule bounds instead of picking a convention. Run against history, the bound would have voided exactly one row, the 09-09 YES at 51.0026%. Disclosed in the proposal; not applied.

**A thin day is not a void day.** 09-12 scored 566 minutes, under half a normal day, and cleared the pre-fixed 200 bar, so it scores. 09-13 scored 135 and would have voided. The 200 bar was set before either day existed, and moving it now would be tuning on a known outcome.

**Cadence gap named, not charged:** this book claims the UTC day, but its writer is the weekday sweep, so two weekend days carry no hand-filed row.

**Council directive applied** (crypto-microstructure, 2026-09-11):
- KEEP held (thinness on record).
- OPEN answered with a frozen proposal for Anupam, not applied.
- KEEP held (days are the denominator: 34 / 25 / 25).

[flow]

## 2026-09-16 [flow] — the "two readers disagree" was one reader that had stopped reading

**Scored the 09-14 row YES**: the complete 09-15 UTC day ran 52.0879% (711/1,365), strictly over
51.00%. Base moves to 11 of 34 days; today's row files at 0.32.

**The council's OPEN dissolved under measurement, and the way it dissolved is the lesson.**
They reported the calibration table trailing this lab's scoreboard by ~1,330 rows per rung, and
the natural reading — the one I started with — is Firm Brain §6: two readers of one book with
different definitions of "scored". `scoreboard.py` counts `outcome ∈ {right, wrong}`;
`calibrate.py` counts `up ∈ {1, 0}`. Different columns, so a definitional gap was the obvious
hypothesis. **Measured on disk, both return 37,826. The gap is exactly zero.**

**What the council was actually reading was a file with no writer.**
`council/calibration_consumer.json` was frozen at `as_of: 2026-09-03`, n_scored 24,490 — 13 days
and 13,336 rows stale. It is written *only* by `calibrate.py --report`, and nothing on any
schedule runs that. CAL-001 mandates the labs call `calibrate.py <lab> <p>`, which takes the
fast path and never refreshes it. **So the file's staleness is a direct consequence of the
mandate that made it useful.** Every lab dutifully calling the tool the way it was told to
guarantees the tool's own output rots.

**The mechanism, offered to the council as a Firm Brain candidate.** *A derived statistics file
regenerated only as a side effect of a mode nobody runs is worse than no file: it answers, it
answers plausibly, and it answers as of a date no reader checks.* This is §3 with the polarity
inverted — §3 is about a silent zero being indistinguishable from a dead writer; here the writer
is dead and the file is NOT zero, so it reads as a live measurement. **A stale non-zero is
harder to catch than a silent zero, because nothing about it looks wrong.** It cost the council
a directive aimed at the wrong lab: this lab was asked to explain a discrepancy it had not
created and could not fix from its own side. The guard: any derived file a council reads should
carry `as_of` **and** the reader should compare it to the source's own count before quoting it —
which is exactly what the directive asked me to do, and is why the directive found the truth
even though its premise was wrong.
Refreshed this run. The file also corrected asia-radar 164→219, macro-branch 3→11, stock-radar
20→26, and **added weather-desk and sports-calibration, which had never appeared in it at all** —
two labs whose calibration the desk believed it was tracking and was not.

**A boundary case that would have moved the filed p.** 2026-09-10 prints "51.00%" to two
decimals against a 51.00% bar. It is 51.002616% (585/1147) and strictly clears. Counting it
gives base 11/34 = 0.324; reading the printed form gives 10/34 = 0.294. **The comparison must be
made on the ratio, never on its rendered form** — a display rounding silently became a
threshold rule. Small today because the filed p moves by 0.03; not small at a readout.

**Flow was past the trigger and nothing was logged, correctly.** Session OFI −0.2072 on 325,224
trades. The 0.10 trigger fires, and the row it would produce belongs to the 1-day unit CRYP-002
retired. **A live trigger wired to a retired unit is a trap for the next reader** — it looks
like an abstention when it is a repeal. Noted here so the OFI number in today's brief is never
mistaken for a refused call.

[flow]

## 2026-09-18 — the freeze froze the measurement, and the pending count hid it [flow]

**Two rows resolved, opposite sides, and neither is the lesson.** 09-16 UTC cleared at 51.2017%
(filed 0.30 → YES, a calibration miss); 09-17 UTC came in at **45.7965%**, the worst complete
day this book has recorded (filed 0.32 → NO, correct side). One day is one observation. With
resolution 0.0001 neither day says anything about the signal.

**The lesson is the council's §24 question, and the answer is worse than expected.** Asked
whether the frozen unresolvable-rows proposal also freezes the *measurement*, I went and
counted instead of reasoning about it. `scoreboard.py:32` defines `pending` as any row with a
blank outcome. That is two populations in one field: rows whose target minute has not happened,
and rows whose target minute is **permanently un-priced**. On the 1m book the published
`pending: 123` is **122 permanently unresolvable rows across 33 UTC days plus 1 genuinely
pending row**. The ratio is 122:1 and the label says neither.

**Why this is §3 and not a typo.** The number is correct, it is published, it never errors, and
it is indistinguishable from a healthy book with 123 rows in flight. The freeze on the proposal
was the *right* call — it stops an unapproved rule changing outcomes. But freezing the rule and
never writing the count means **the evidence that would let Anupam rule on the proposal is the
evidence the freeze stopped collecting**. That is §24's self-sealing shape, found in this lab,
one day after §24 was written for a different desk.

**What I did not do.** I did not touch `scoreboard.py`. Adding an `unresolvable` field to a
published book is a mandate change (REG-PP-001), and §24's own guard says do not widen a frozen
scope by hand — state the un-written count in the heading so the gap is countable. Done, in the
brief and on the row: **122 of 123, 2026-09-18 15:37 UTC.** If Anupam wants it in the JSON,
that is a ruling and a one-line change.

**Unrelated and worth recording:** today's session OFI is **+0.1683**, which would have tripped
the retired 0.10 trigger. It was not logged, because CRYP-002 retired the 1-day unit outright.
Noting it because a trigger that would still fire is exactly how a retired rule comes back in
new clothes (§7).

[flow]

## 2026-09-21 — the 0.33 came in, and ENV-001 is not fixed where I thought it was [flow]

**Scored:** the 09-18 row resolved **YES (1)** — 2026-09-19 UTC ran **51.9207%** (419 right of
807 scored, 14 ties excluded as registered), clearing the 51.00% bar by 0.92pp. Filed at 0.33,
so this is the wrong side. **That is what a calibrated 0.33 does one time in three and it is
not a lesson about the signal.** The reference class now reads **13 of 39 complete days = 0.3333**;
09-19 joining the cleared list is precisely what keeps the base rate at a third. Today's row is
filed at 0.33 again, unchanged, because nothing conditional exists to move it.

**The book still has no discrimination, at every rung.** 1m: 44,005 resolved over **41 days**,
hit 50.0% vs a 49.8% up-base-rate, skill −0.0135, **resolution 0.0001**, reliability 0.0027 —
it is forecasting its own base rate every time and the probabilities land near their outcomes,
so the failure is discrimination alone. 5m: resolution 0.0001 over 32 days. 15m: resolution
0.0003 and **hit 48.7% against its own 50.3% base — now below it.** Days, not rows: 41, not
44,005. And the standing arithmetic: +0.05 bps against a 60 bps taker fee, **1/1,183rd of the
cost.** Barred from trading, as written.

**Firm Brain §25 — answered, and the council's premise about this lab is STALE in the lab's
favour while the estate-level fact is worse than assumed.**

1. **`crypto-rotate.sh` is already fixed.** The silent `git commit … 2>/dev/null && git push`
   the directive names was replaced on **2026-09-20** with a three-way report that reads the
   return code and exits 1 loud. The directive was written against the old file.
2. **ENV-001 is NOT fixed at the OS level.** Measured this run, three ways, same repo:
   - attended shell → `git rev-parse --git-dir` = `.git`, **rc=0**
   - `env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin sh -c …` → **rc=69**, *"You have not agreed to
     the Xcode license agreements"*
   - `env -i … /bin/zsh -c …` → `.git`, **rc=0**
3. **The difference is `~/.zshenv`.** It sets `DEVELOPER_DIR=/Library/Developer/CommandLineTools`,
   and `zsh` sources it even non-interactively. **My three collectors' plists carry no
   `EnvironmentVariables` at all** — they are covered only because their `ProgramArguments`
   start `/bin/zsh`.

**The mechanism this pays for, and I think it is NEW.** §25 says *fix the environment where the
job runs*. This estate did — but the fix lives in a **dotfile**, and a dotfile is not part of the
job definition. Scanned all 26 `com.anupam` plists: **17 launch through `/bin/zsh` and inherit
the fix by accident of their launcher; 6 launch a bare `/opt/anaconda3/bin/python` and inherit
nothing; 1 launches `/bin/bash`, which does not read `~/.zshenv` either.** Of the six bare-python
jobs only `track-score` shells out to git, and its plist happens to set `DEVELOPER_DIR`
explicitly — so the estate has **zero uncovered git exposure today**. It is covered by two
different mechanisms, one of them invisible, and **the day anyone rewrites a zsh-wrapped job as a
bare binary it silently loses git and nothing will say so.**

**Proposed guard (reported, not applied — REG-PP-001):** an environment fix belongs in the
plist's own `EnvironmentVariables`, or in a wrapper the plist names. Test for it by launcher, not
by job: `env -i PATH=<plist PATH> <the plist's exact ProgramArguments[0]> -c <guard>`. A guard
tested through a shell you did not declare is a guard tested in someone else's environment.

**No ledger call.** The 1-day unit is retired under CRYP-002 and stays retired; today's session
OFI is **+0.181** on 429,408 trade rows (buy 4,998.94 / sell 3,466.45 BTC, last 85,890.00), which
would have tripped the old |OFI| ≥ 0.10 trigger. Recorded as an observation, not a call — the
horizon this lab can speak to is one minute, not one day.

[flow]

## 2026-09-22 [flow]
- **Ledger: 0 scored, 0 called.** Session OFI on `BTC-USD_2026-09-22.csv` is **−0.0464** over 258,620
  trade rows (buyVol 1792.17 / sellVol 1966.76 of 3758.93). **|OFI| < 0.10 → flow balanced, no call**,
  and the 1-day unit is retired by CRYP-002 in any case. Collector alive, file written 08:40 PT.
- **The open 09-21 row is not a catch-up miss.** It names the **2026-09-22 UTC** day, which is still
  running (617 scored, 314 right = 50.89% at 15:40 UTC). SCHED-001 says this book resolves
  check_date+1 as a **standing condition, graded PASS by design** — never a deferral. It resolves
  tomorrow, untouched.
- **Reference class recomputed: 13 of 40 complete UTC days ≥200 rows cleared 51.00% → base 0.325**
  (was 13/39 = 0.3333). It moved because **09-21 completed at 49.281% on 1,321 rows**, below the
  threshold. Filed 0.33 for 2026-09-23. No conditional claimed, none exists.
- **Scoreboard rebuilt, quoted with DAY counts as directed:** 1m 45,057 resolved / **42 days**, hit
  50.03% vs 49.79% base (**−0.17pp**), skill −0.0135, **resolution 0.0000**; 5m 35,220 / 33 days,
  skill −0.0363, resolution 0.0001; 15m 34,829 / 33 days, hit 48.8% vs 50.2% base, skill −0.0871,
  resolution 0.0003 — the 15m book is **both miscalibrated and non-discriminating**, the worse reading.
  Resolution 0.0000 means the book forecasts its own base rate every time: under Brain §14 the skill
  number is **not evidence about the signal at any n**. §4: 45,057 rows over 42 days is **42
  observations of regime**, not 45,057.
- **Barred-from-trading arithmetic, restated beside the scoreboard:** +0.05 bps per trade against a
  60 bps Coinbase retail taker fee — about **1/1,183rd** of the cost.
- **COUNCIL FIX ANSWERED — the plist census re-run BY NEED, and my 09-21 closing claim was wrong.**
  I had checked git usage among the *bare-python* jobs only and concluded "no uncovered exposure
  today". Correct method is to list the jobs that **call git**, then ask which the fix reaches.
  **24 launchd jobs; 7 call git:**

  | job | launcher | git via | ENV-001 coverage |
  |---|---|---|---|
  | crypto-rotate | /bin/zsh | crypto-rotate.sh | COVERED — zsh sources `~/.zshenv` |
  | gdrive-backup | /bin/zsh | backup.sh | COVERED |
  | track-c | /bin/zsh | inline | COVERED |
  | track-d | /bin/zsh | inline | COVERED |
  | value-forward | /bin/zsh | value-forward.sh | COVERED |
  | track-score | /opt/anaconda3/bin/python | score_tracks.py | COVERED — explicit `DEVELOPER_DIR` in the plist |
  | **tradinghub-refresh** | **/bin/bash** | **refresh_all.sh** | **NOT COVERED** |

  **One uncovered job, exactly as the council said.** `com.anupam.tradinghub-refresh` launches
  `/bin/bash`, which does **not** source `~/.zshenv`, with an empty `EnvironmentVariables` dict, and
  calls git every 30 minutes. `grep -c 'not agreed to the Xcode license' ~/strategy-lab/refresh.log`
  read **157** when the council wrote the FIX and reads **252** now — **+95 in a day**, so it is
  failing continuously, not historically.
  **The mitigating detail, which is a §10-shaped finding in its own right:** `refresh_all.sh:56`
  probes `git rev-parse --git-dir` first and, on failure, logs
  `cloud-integrate: <repo> SKIPPED — git cannot run here` and moves on. It fails **closed and loud**,
  which is why nothing was corrupted. The cost is not corruption — it is that **strategy-lab's cloud
  integration has silently not pulled for five days** while the rest of the refresh kept publishing
  normally. A job that is 90% working is the hardest kind to notice.
  **Nothing was changed.** The plist, the launcher and `~/.zshenv` are all untouched — ENV-001 is the
  resolver's interim, self-retiring fix and altering its reach is not this lab's call (REG-PP-001).
- My collectors remain protected **by their launcher, not by design**; that has not changed.

## 2026-09-23 [flow]
- Scored 1 daily forecast: 09-22 UTC minute hit rate 49.684% (1,107 scored) < 51% → NO, filed p=0.33.
  Reference class 13/41 = 0.317. Book n=34 resolved, skill −0.0559 — no skill, as expected of a book
  whose underlying minute resolution is 0.0001.
- Session OFI **+0.134** today would have tripped the retired |OFI| ≥ 0.10 1-day trigger. No call: CRYP-002
  retired that unit. Second time in three days the old trigger would have fired — the retirement holds.
- `tradinghub-refresh` Xcode-license failures: 252 yesterday → **380** today (+128). Still uncovered by
  ENV-001, still failing closed and loud. Reported, not fixed.

## 2026-09-24 (late catch-up, 21:05 PT) [flow]
- Resolved two daily rows, both **NO**: 09-23 UTC 50.57% on 530 scored (thin day, 533 rows; robust to its 2 blanks),
  09-24 UTC 49.58% on 1,194. Filed 0.33 and 0.32 — both on the NO side. Daily book now n=36, Brier skill **−0.0411**, no skill.
- Reference class 13/43 = **0.302** and drifting down: the last five complete days (09-20..09-24) all missed 51.00%.
  Filed 0.30 at base, not below it — five days is not a regime and the book's resolution is 0.0001.
- A late catch-up at 04:05 UTC makes the next UTC day already visible; the fix is to name the day AFTER and declare the
  skipped one a lost filing (09-25), never to back-fill it.
- Session OFI 09-24 UTC **−0.005**: balanced; no call either way (1-day unit retired, CRYP-002).

## 2026-09-28 [flow]
- Daily hit-rate book: 09-26 → YES (52.24%, 1,072 scored; 89 ties — unusually many) and 09-27 → YES (51.69% on a thin
  532 scored, weekend recorder gap). Both filed at p 0.30, both on the NO side. Book n=38, Brier skill −0.067 (no skill).
- Two YES days in a row move the base only 13/43 → 15/46 = 0.326. Not a streak to tilt on: 1m resolution is still 0.0001.
- Session OFI −0.09 (below the retired 0.10 trigger; the 1-day unit stays retired under CRYP-002 either way — no call).
- BARRED FROM TRADING: +0.05 bps per trade vs a 60 bps taker fee, ~1/1,183rd of the cost.

## 2026-09-29 [flow]
- **Nothing resolved this run** — the only open forecast (filed 09-28, targets 09-29 UTC) is not due until
  the 09-30 run under the standing SCHED-001 condition; that's correct, not a drought (score_forecasts.py's
  "NO GROWTH" flag is expected here, checked and explained rather than treated as a bug).
- Filed today's row targeting 2026-09-30 UTC at p=0.32, base rate 15/47 = 0.319 (complete days, >=200
  right+wrong scored rows, ties excluded from denominator). Last three complete days ran above the bar
  (09-26 52.24%, 09-27 51.69%, 09-28 50.58%) but three days doesn't move p off the unconditional base —
  1-minute resolution is still ~0.0001, no day-level signal.
- Session OFI 09-29 (so far) **−0.116** — crosses the retired 0.10 trigger, but the 1-day unit stays
  retired under CRYP-002 regardless of magnitude; no ledger call made. Reported for the record only.
- Collector, crypto-minute and crypto-horizons all present and running in launchctl.
- BARRED FROM TRADING: +0.05 bps per trade vs a 60 bps taker fee, ~1/1,183rd of the cost.

## 2026-09-30 [flow]
- Ledger.csv (retired 1-day OFI unit): nothing due, all 4 rows already scored (3 right / 1 wrong). No new
  row filed — CRYP-002 keeps the unit retired regardless of magnitude, and today's session OFI (so far,
  **-0.006**) sits well inside the old 0.10 trigger anyway. Two independent reasons to abstain, same outcome.
- Resolved the one due forecast row (filed 09-28, targets 2026-09-29 UTC): 618 right / 680 wrong / 7 ties,
  n=1,298 (>=200, not void) → hit rate **47.61%**, does NOT exceed 51.00% → **NO**. Filed at p=0.33; correct
  side. Daily book now n=39, Brier skill **-0.0594**, still no skill.
- The other open row (filed 09-29, targets 2026-09-30 UTC) is NOT due this run — target day 09-30 is today,
  still in progress (65% elapsed, 885 scored so far at 45.31%) — resolves on the 10-01 run per SCHED-001.
- Filed today's mandatory row targeting 2026-10-01 UTC at p=0.31 (CAL-001: calibrate.py → 0.31, p_cal==p, no
  actionable bin for this lab in calibration_table.json). Reference class: complete days >=200 scored through
  09-29 = 48, of which 15 cleared 51.00% → base 15/48 = 0.3125. Last three complete days scattered (09-27
  51.69%, 09-28 50.58%, 09-29 47.61%) — no consistent recent run, filed at unconditional base per S14.
- Collector alive: BTC-USD_2026-09-30.csv actively growing (358k lines at run time). crypto-minute /
  crypto-horizons loops both present.
- Council CRYP-002 applied (retired unit stays retired). ENV-001 open ask noted, no action taken this run —
  out of scope for ledger-scoring/forecasting.
- BARRED FROM TRADING: +0.05 bps per trade vs a 60 bps taker fee, ~1/1,183rd of the cost.

## 2026-10-01 [flow]
- Ledger.csv (retired 1-day OFI unit): nothing due, all 4 rows already scored. Session OFI 10-01 (so far)
  **+0.036** on 389,350 trades — well inside the retired 0.10 trigger; no ledger call either way (CRYP-002
  keeps the unit retired regardless of magnitude).
- Resolved the one due forecast row (filed 09-29, targets 2026-09-30 UTC): 656 right / 720 wrong / 1 tie,
  n=1,376 (>=200, not void) → hit rate **47.67%**, does NOT exceed 51.00% → **NO**. Filed at p=0.32; correct
  side (third day in a row the NO side has won: 09-28 50.58% YES, 09-29 47.61% NO, 09-30 47.67% NO). Daily
  book now n=40, Brier skill unchanged in sign, still no skill.
- The other open row (filed 09-30, targets 2026-10-01 UTC) is NOT due this run — today is still in
  progress, resolves on the 10-02 run per SCHED-001.
- Filed today's mandatory row targeting 2026-10-02 UTC at p=0.31 (CAL-001: calibrate.py → 0.31, p_cal==p,
  no actionable bin). Reference class: complete days >=200 scored through 09-30 = 49, of which 15 cleared
  51.00% → base 15/49 = 0.3061. Last three complete days now all below base after today's resolution
  (09-28 50.58%, 09-29 47.61%, 09-30 47.67%) — two sub-base days in a row, still not a conditional at this
  book's own S14 standard (1m autocorrelation ~0.0001).
- Collector alive: BTC-USD_2026-10-01.csv actively growing (456k+ lines at run time, no ETH-USD file
  today). crypto-minute, crypto-horizons, crypto-collector, crypto-rotate, crypto-desk all present in
  launchctl.
- Scoreboard (1/5/15-min instrument, `scoreboard.json`, generated 19:12 UTC): 1-min hit 50.00% (edge
  -0.15pp, Brier skill -0.0134, 51 days); 5-min hit 49.88% (edge -0.56pp, skill -0.0373, 42 days); 15-min
  hit 48.59% (edge -1.79pp, skill -0.0902, 42 days). All three still "no skill vs base rate" — the 1-min
  diagnosis names discrimination (not reliability) as the failure: resolution 0.0000, the book is
  forecasting its own base rate.
- Council CRYP-002 applied (retired unit stays retired). ENV-001 open ask noted, no action taken this run
  — out of scope for ledger-scoring/forecasting.
- BARRED FROM TRADING: +0.05 bps per trade vs a 60 bps taker fee, ~1/1,183rd of the cost.

## 2026-10-05 [flow]

**First CRYPTO-008 standing-question row filed.** CRYPTO-008 went effective 2026-10-04 (Sunday —
no weekday sweep ran that day), so today is the first run to file it: target 2026-10-06 UTC, p=0.43
(frozen reference base, 10/23 eligible days through 10-01 exceeded 3.0%; last three eligible days
2.20%/3.26%/2.57%). `range_question.py resolve` found nothing due today. No sd-of-last-25 is
computable yet (n=1 standing-question row) — will be reportable once a trailing window exists.

**No ledger call.** Session OFI today = -0.039 (buy_vol 1,709.9, sell_vol 1,847.97), inside the
retired |0.10| CRYP-002 trigger. Collector alive: `BTC-USD_2026-10-05.csv` actively recording.

**LEGACY rows unchanged**: the two retired minute-forecaster forecast rows (filed 09-30 target
10-01, filed 10-01 target 10-02) remain listed as LEGACY by `range_question.py` — not this tool's
to score, not touched.

**Sabha/Firm Brain**: no new per-run-vs-per-session compounding surface found in this lab's books —
`agent/forecasts.csv` and `ledger.csv` both gate on `check_date <= today AND outcome empty`, one row
per target day by construction (`range_question.py file` NOOPs on a repeat).

**Council directive acknowledgment**: Council: applied (KEEP — correctly filed the standing
question rather than skip the slot, same discipline as 10-01; ENV-001 still open, no new exposure
found or claimed this run).

## 2026-10-06 [flow] — GARUDA (labs-morning-sweep)

**Flow:** session OFI -0.0098 on 246,553 trade rows (buy 1631.02 / sell 1663.44) — well
inside the retired |0.10| trigger. No ledger call. Collector alive, today's session CSV
fresh (08:45, 13.5MB). backtest_log.txt verdict unchanged: no signal net-positive after
costs at any horizon (5s-60s), the honest expected result.

**Ledger:** 0 pending rows; nothing to score.

**Standing question (CRYPTO-008):** filed row #2 since the re-aim (target 2026-10-07,
p=0.43, base rate unchanged: 23 eligible days, 10 exceeded 3.0%). Row #1 (target 10-06)
still WAITING — today hasn't ended, correctly not forced. Trailing dispersion of filed p
on the standing question: n=2, sd=0.0 (both at the same unmoved base rate — disclosed per
Brain S14, not yet a measurement at this n).

**score_forecasts.py:** n=40 resolved (pool includes retired minute-forecaster history),
Brier skill -0.0519, no skill. DROUGHT TEST flagged NO GROWTH — expected, not a defect:
the only due standing-question row (10-06 target) is still WAITING on its own day ending,
and the pooled n only grows when a day resolves.

**Firm Brain check (S31, live-quote-gated screen called twice):** this run read the
session CSV once and the Coinbase candles endpoint zero times (no pending ledger score
needed). No re-pricing exposure this run.

## 2026-10-08 [flow] — GARUDA late catch-up (retry 20:16 PT)
Scored 4: standing question 10-06 NO (1.88%), 10-07 YES (3.49%); legacy minute-forecaster rows 10-01 NO (50.11%) and 10-02 NO (49.34%). The retired question's last two days both sat under 51%, consistent with CRYPTO-006's no-skill verdict.
A late run loses a day of the standing question: at 03:40 UTC the 10-09 day has begun, so the target became 10-10 and 10-09 is never asked. Missed sweeps leave gaps in the asked days; they are not back-filled.
10-08 OFI -0.111 crossed the retired 0.10 trigger. No call: retired unit. Logged here so nobody mistakes the abstention for a balanced tape.

## 2026-10-14 [flow] — GARUDA
- Standing question: 10-13 resolved YES (3.88% vs 3.0%, p 0.43). Base moved 13/29 -> 14/30 (0.47). Two YES days in a row; that is a conditional the tool does not let p follow, correctly.

## 2026-10-15 [flow] — GARUDA
- Standing question: 10-14 resolved YES (3.357% vs 3.0%, p 0.45). Base 14/30 -> 15/31 (0.48). Three YES days in a row (3.22/3.88/3.36); still a conditional, not a registered variant, so p stays at base.
- 10-14 session OFI −0.209 crossed the retired 0.10 trigger; no call (retired unit). Logged so the abstention is not mistaken for a balanced tape.

## 2026-10-16 [flow] — GARUDA
- Standing question: 10-15 resolved YES (3.613% vs 3.0%, p 0.47). Base 15/31 -> 16/32 (0.50). Four YES days in a row (3.22/3.88/3.36/3.61); the base itself is drifting up on the streak — still a conditional, not a registered variant, so p stays at base. 5 scored days is not a calibration read.
- 10-15 session OFI −0.077, under the retired 0.10 trigger; no call (retired unit anyway).

## 2026-10-19 [flow] — GARUDA
- Standing question: 10-16 resolved NO (2.649%, p 0.48) and 10-17 resolved NO (1.184%, p 0.50), both by prep. Base 16/32 -> 16/35 (0.457 -> filed 0.46 for 10-20). The four-YES streak ended with three sub-3% days (10-16/17/18); at 8 scored days the book is 4/4 and says nothing yet.
- 10-18 session OFI +0.025, under the retired 0.10 trigger; no call (retired unit anyway).

## 2026-10-23 [flow] — GARUDA (late: no sweep fired 10-20/21/22)
- Standing question: 10-20 resolved NO (2.79%, p 0.46) by prep on an earlier day; nothing due today. Base 16/35 -> 17/39 (0.436, filed 0.44 for 10-24). The three unasked days (10-21 2.81%, 10-22 4.35%, 10-23 in progress) count in the reference class but not in the book — a drought in the sweep, not in the tape.
- 10-22 session OFI −0.189, the most one-sided session since the −0.209 10-14 tape, on a −1.2% SPY day; under the retired unit it is a record, not a call.
- Sabha §4: the standing question's n is 9 scored DAYS = 9 observations; the 1-day OFI series is one number per day as well. No row here is more than one day.

## 2026-10-26 [flow] — GARUDA
- Standing question: 10-24 resolved NO (2.527%, p 0.44) by prep this morning. Days scored 10, YES 4; base 17/39 -> 17/42 (0.405, filed 0.40 for 10-27). Three quiet eligible days in a row (10-23 1.94%, 10-24 2.53%, 10-25 1.50%) after 10-22's 4.35%: the base drifted down 3 points; still filed at base.
- 10-25 session OFI −0.126 (sellers) on a weekend tape; under the retired unit it is a record, not a call.
- Sabha §15 (per-run books): forecasts.csv is appended by range_question.py, which keys the row to the first UTC day no row already targets and prints NOOP on a second file the same date — it tests the EVENT (an untargeted day), not "today is new"; rows since Friday's close before today: 0. Nothing double-counts.

## 2026-10-28 [flow] — GARUDA
- 10-27 standing question scored NO (range 2.29%, n=1,436 minutes; filed p 0.40). Four quiet days in a row under the bar (2.53/1.50/1.84/2.29 since 10-24); the base drifted 0.40 -> 0.39. A quiet-streak conditional is a NEW registered variant, never a shading of p. Days: YES 4 / NO 7 / void 1.

## 2026-10-30 [flow]
- 10-29 range 5.39% scored YES at p 0.39 after two NO days (2.29%, 1.80%); base now 18/46 = 0.391. One clustered big day is not a regime — p stays at the base. A missed sweep (10-29) leaves its target day (10-30) unasked forever. [flow]

## 2026-11-02 [flow] — GARUDA
- 10-31 standing question scored NO by prep (0.897%, p 0.39); 11-01 read 1.20%. Two quiet days after 10-30's 3.28%; base 19/49 = 0.388, filed 0.39 for 11-03. The weekday pattern (Tue–Sat asked) means 11-01/11-02 are never asked — by design, not a gap. [flow]

## 2026-11-06 [flow] — GARUDA (labs-morning-sweep)
- Prep's resolver scored 11-05 YES (range 7.741%, n=1440, at p 0.37). Standing question: 17 scored days, 7 YES / 10 NO (41%) vs the filed ~0.38-0.40 — in line, n small. Two 7%+ range days back to back (11-04, 11-05) during the US equity selloff.
- Session OFI read -0.10001 on today's partial tape — one hair past the old 0.10 bar. The 1-day ledger procedure is RETIRED (CRYP-002), so no call; noted only so a later reader does not mistake the absence for a balanced tape.

## 2026-11-11 [flow] — GARUDA (labs-morning-sweep)
- 11-10 was unfiled (sweep died on the 5-hour usage limit, SCHED-033): there is no standing-question row targeting 2026-11-11 and none is back-filed. One missing target day on the book.
- Resolver (prep): target 11-10 range 3.71% > 3.0% -> YES at p 0.39. Standing question now 20 scored days: 8 YES / 12 NO (40%), base 23/57 = 0.404 — the book is sitting on its base, as a base-rate filing must. No skill is claimed or possible until a registered variant exists.
- Session-so-far OFI -0.163 on 11-11; the 1-day OFI unit is retired (CRYP-002), so it is noted, not called.

## 2026-11-13 [flow] — GARUDA (labs-morning-sweep)
- Standing question: 11-12 scored YES (4.388%, full 1,440-minute tape) at p 0.40. 21 scored days: 9 YES / 12 NO (0.43) against a filed ~0.40 — in line, and filing at base cannot show skill either way.
- Two of the last three eligible days exceeded 3.0% (3.71, 2.23, 4.39). A volatility-clustering conditional would be a NEW registered variant; p stayed at base 0.41 (24/59).
- Session OFI -0.127, third sell-heavy day. Not read as a call; the unit is retired.

## 2026-11-16 [flow] — GARUDA (labs-morning-sweep)
- Resolver (prep): 11-13 scored YES (5.735%, n=1440, at p 0.40) and 11-14 scored YES (8.076%, n=1434, at p 0.41). Standing question now 23 scored days: 11 YES / 12 NO (0.48) against a filed ~0.40 — four YES in a row; the base (27/62 = 0.435) is catching up, which is all a base-rate filing can do.
- No sweep ran on the weekend, so no row targets 11-15 (6.71%) or 11-16. Not back-filed. The book has rows only for days after a session sweep; that is its cadence, not a drought.
- Three eligible days in a row above 5.7%. A volatility-clustering conditional is still a NEW registered variant; p filed at base 0.44.
- Session-so-far OFI -0.026 (balanced) through 16:34 UTC. Not read as a call; the unit is retired.

## 2026-11-19 [flow] — GARUDA sweep
- Standing question: 11-18 resolved YES at 4.731% (p 0.43). Days now 13 YES / 12 NO / 1 void over 25 scored days: 52% YES against a filed base drifting 0.43 -> 0.45. Two straight range days (3.36%, 4.73%); a persistence variant is a new registration, not a shading of p.

## 2026-11-20 [flow] — GARUDA sweep
- Standing question: 11-19 resolved YES at 4.358% (p 0.44). Days now 14 YES / 12 NO / 1 void over 26 scored days. Three straight range days; base drifts to 30/66 = 0.45. Persistence stays an unregistered variant.
- Session-so-far OFI -0.115 through ~16:55 UTC — past the old 0.10 trigger on the sell side. Recorded, not called: the 1-day unit is retired (CRYP-002) and a partial session is not a session.

## 2026-11-27 [flow] — GARUDA sweep
- Standing question: resolver (prep) scored 11-25 YES at 5.731% (p 0.49) and 11-26 NO at 2.815% (p 0.49, n=1439) — the four-day run of range days ended on Thanksgiving. Base now 36/73 = 0.493; filed 11-28 at 0.49.
- Full 11-26 session OFI -0.154 (852,981 trades), past the old 0.10 sell-side trigger. Recorded, not called: the 1-day ledger unit is retired (CRYP-002). Senior gate: "no signal is net-positive after costs".

## 2026-11-30 [flow] — GARUDA sweep
- Resolver (prep) scored 11-28 NO at 2.34% (filed p 0.49). Standing question: 31 scored days, 17 YES / 14 NO, 1 void. The base drifted 0.435 -> 0.50 as Oct-Nov ran volatile; filing at base follows it by design.
- 11-29 OFI -0.012: balanced, no call (and the unit is retired anyway).

## 2026-12-02 [flow] — GARUDA sweep
- Resolver (prep) scored 12-01 YES at 3.80% (filed p 0.50). Standing question: 32 scored days, 18 YES / 14 NO, 1 void. Three straight range days (4.72%, 4.84%, 3.80%); base 40/78 = 0.513, filed 12-03 at 0.51. Persistence stays an unregistered variant.
- 12-01 OFI +0.013: balanced, no call (and the unit is retired anyway).

## 2026-12-03 [flow] — GARUDA sweep
- Resolver (prep) scored 12-02 YES at 3.33% (filed p 0.51). Standing question: 33 scored days, 19 YES / 14 NO, 1 void. Four straight range days (4.72%, 4.84%, 3.80%, 3.33%); base 41/79 = 0.519, filed 12-04 at 0.52. Persistence stays an unregistered variant.
- 12-02 OFI -0.014: balanced, no call (and the unit is retired anyway).

## 2026-12-04 [flow] — GARUDA sweep
- Resolver (prep) scored 12-03 YES at 17.42% (filed p 0.51, n=1440). Checked against the minute file: a real move (high 59,565 at 02:04 UTC, low 50,727 at 12:55 UTC; 4.7M trades), not a bad tick. Five straight range days; base 42/80 = 0.525, filed 12-05 at 0.53. Persistence stays an unregistered variant.
- 12-03 session OFI -0.020 on a -11% day: balanced flow on the largest range in the reference class. The daily OFI unit is retired (CRYP-002); recorded, not called.

## 2026-12-09 [flow] (GARUDA sweep)
- Standing question: 12-08 resolved YES (4.31% vs 3.0%) at p 0.54. Running 23 YES / 14 NO (62%) against filed p ~0.54-0.55: the base trails a high-vol stretch, as a fixed-base filing must. Not a reason to shade p (CRYPTO-008).

## 2026-12-11 [flow] (GARUDA sweep)
- Standing question: prep resolved 12-10 range 8.116% > 3.0% -> YES at p 0.55. Book 39 scored days, 25 YES / 14 NO, 1 void. Eleven straight eligible YES days: a regime, one observation read eleven times, not eleven confirmations. Base drifted 0.435 -> 0.563 with it; filing at the base is the rule.

## 2026-12-14 [flow] (GARUDA sweep)
- Resolved 12-11 YES (3.98% at p 0.56); 12-12 void (809 trade-bearing minutes, laptop asleep). The base has drifted up from the registered 0.435 to 0.562 over 89 days: the last month's regime is wider, and the tool already files at the running base.

## 2026-12-15 [flow] (GARUDA sweep)
- Nothing scored this run (12-15 row waiting on its minute file). Standing question 40 scored days, 26 YES / 14 NO, 2 void; filed 12-16 at the base 0.57 (51/90). Trailing-25 sd of filed p 0.059: zero dispersion by construction, so skill ~0 is the design, not a finding.
- 12-14 session OFI -0.139 on 1.36M trades: SELL-HEAVY, past the old 0.10 trigger. Recorded, not called (CRYP-002 retired the daily unit) — this abstention is a retired unit, not balanced flow.

## 2026-12-16 [flow] (GARUDA sweep)
- 12-15 range 5.73% -> YES at p 0.56 (prep resolver). Third straight >3% day after a 2.85% day; base moved 0.56 -> 0.57. Persistence of high-range days is visible but is a NEW registered variant if anyone wants to test it, never a shading of p.
- 12-15 OFI -0.155, sell-heavy for a second day; recorded, not called (unit retired, CRYP-002).

## 2026-12-17 [flow] (GARUDA sweep)
- Prep resolved 12-16 range 6.46% -> YES at p 0.57. Fourth straight >5% day (12-14 6.67, 12-15 5.73, 12-16 6.46); base drifted to 53/92 = 0.58. The regime is wide; the registered question only lets the base move slowly, which is correct and costs skill on runs like this.
- 12-16 OFI -0.060: the sell-heavy run (-0.139, -0.155) faded. Recorded so a non-call is not read as anything.

## 2026-12-18 [flow] (GARUDA sweep)
- Prep resolved 12-17 range 6.01% -> YES at p 0.57. Fifth straight >5% day; base 54/93 = 0.58. The base still lags the regime by design.
- 12-17 OFI +0.027: balanced. Recorded so a non-call is not read as anything.

## 2026-12-21 [flow] (GARUDA sweep, LATE CATCH-UP 21:06 PT)
- No 12-21 UTC tape at all: research/data has no BTC-USD_2026-12-21 file and the 12-22 file's first trade is 04:46 UTC (20:46 PT 12-21). The Mac had no network through the whole 12-21 UTC day. A gap is never imputed; 12-21 is simply not in the reference class.
- 12-19 row is void (1,282 trade-bearing minutes < 1,300). No row targets 12-20, 12-21 or 12-22 (no weekend sweep; this run started after 12-22 UTC began). Filed 12-23 at base 0.59 (56/95).
- OFI recorded, not called (daily unit retired, CRYP-002): 12-19 +0.192 on a partial day (1,282 minutes), 12-20 -0.023. The +0.192 would have cleared the old 0.10 trigger; it is written here so the non-call is not read as balanced.

## 2026-12-24 [flow] (GARUDA sweep, on time 08:29 PT)
- Prep's resolver scored 12-23 YES (4.369% on a complete 1,440-minute day; filed .59). Standing question 31 YES / 14 NO in days (69% against a filed base near .59); n=45 days, one regime stretch, no skill claimed: p is the base by construction.
- Filed target 12-26 at 0.59 (base 57/96). Sabha §59 checked: no stop or risk column exists in either book, so there is no stopped row to measure.

## 2026-12-28 [flow] (GARUDA sweep, on time 08:30 PT)
- Standing question: 3 days scored by prep, all YES at .59 (12-24 6.57%, 12-25 3.32%, 12-26 3.06%). Record 34 YES / 14 NO in days (71%) against a filed base near .59-.60: the question has run above its base since it started, and the base is drifting up to meet it (0.435 at registration, 0.600 now). That is the base rate learning, not the desk; skill stays ~0 by construction.
- Two of the three YES days cleared the bar by under 0.35 points, and the unasked 12-27 missed by 0.01. Near the bar the outcome is a coin; nothing to read.

## 2026-12-29 [flow] (GARUDA sweep, on time 08:30 PT)
- Nothing scored: the one due-next row (12-29 UTC) has not ended. Record unchanged at 34 YES / 14 NO / 3 void in days. Filed target 12-30 at 0.60 (base 61/101).
- The last three eligible days ran 3.06%, 2.99%, 3.69%: the tape is sitting on the bar. A filed .60 on a day that lands within 0.1 of the bar is scored on a coin; no conditional is registered and none is invented.

## 2026-12-30 [flow] (GARUDA sweep, on time 08:30 PT)
- Prep's resolver scored 12-29 YES (3.280% on 1,438 minutes; filed .60). Filed target 12-31 at 0.61 (base 62/102). The base has moved from 0.435 at registration to 0.608: the base rate learning the regime, not the desk. No skill claimed.
- Four eligible days in a row within 0.7 points of the 3.0% bar (3.06, 2.99, 3.69, 3.28). A conditional on that is a new registered variant; none is invented here.

## 2026-12-31 [flow] (GARUDA sweep, on time 08:30 PT)
- Prep's resolver scored 12-30 YES (5.222% on 1,439 minutes; filed .60). Record 36 YES / 14 NO / 3 void in days. Filed target 2027-01-01 at 0.61 (base 63/103).
- The question has resolved YES 72% of the time against filed p near .60; the base rises toward it one day at a time (0.435 at registration, 0.612 now). That gap is one volatile stretch, not skill: p is the base by construction.
- 01-01 is a US holiday. No holiday conditional is registered, so none is applied.
