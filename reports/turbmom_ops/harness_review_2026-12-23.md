# How we organise the agents: an outside review and what others published

Asked for by the owner, 2026-12-23.

## What the labs say they do (company accounts, read at the source; no page gives a full method)
| Source | What it says | What we take |
|---|---|---|
| [Anthropic, zeta zeros](https://www.anthropic.com/research/riemann-zeta) | 650 ideas failed in the first session. In the second, about 60 agents: 2 had the key ideas, 13 contributed, 30 found nothing new, 13 checked | twenty failed ideas are few; most agents finding nothing is normal; go deeper, not only wider |
| [Anthropic, black holes](https://www.anthropic.com/research/claude-black-hole-physics) | 22 problems, 2 solved in about six weeks; 61 earlier attempts at one had failed. Agents read each other's progress posts; one saw a pattern, another working on sphere packing made it a method; almost every step computed twice | a shared board, and work that crosses topics; decisive numbers twice |
| [Anthropic, Fermat in Lean](https://www.anthropic.com/research/formalizing-fermats-last-theorem) | agents "quickly lost track of the project's state"; a shared graph of statements fixed it | a short map of claims and what hangs on what, in place of long pages |
| [Anthropic, long-running work](https://www.anthropic.com/research/harness-design-long-running-apps) | makers grade their own work too kindly; a separate evaluator, tuned against a person's judgement; parts removed as models improved | keep the split; test the tester; delete what no longer helps |
| [OpenAI, unit distances](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) | a general model; the key idea came from a distant field, number theory; outside mathematicians checked it. Number of attempts not given | distant fields pay |
| [OpenAI, Navier-Stokes](https://openai.com/index/navier-stokes-solution/) | claims blow-up with smooth forcing, about 10,000 agents, 88 hours, a Lean check; no outside review named. Nothing on turbulence statistics or models | nothing for our rule; scale isn't ours to copy |
| [Google, co-scientist](https://arxiv.org/abs/2502.18864) | ideas compete in pairs; improved versions are added and never replace the old; a meta-review feeds recurring faults back | add, never overwrite; one review across all ideas per round |

**The difference that matters.** Their proofs have an exact, cheap checker, so thousands of tries cost no honesty. Our score isn't such a checker: thousands of tries on it would be
fitting. We need a cheap checker that isn't the score: **a proving ground** of exact limits and calibration flows that rates any equation in seconds.

## Decided by the coordinator from both
1. Build the proving ground. No scored row in it.
2. Close the gaps in the idea rounds that the reviewer found (growers, controls, measure of success).
3. A table by family of flow for each scored version, cited by every direction decision. It may choose a family, never a constant or a form.
4. At most two gate rounds per plan; then run it, shrink it or drop it.
5. **The reviewer's first change, scoring declared, imperfect test versions:** approved by the owner the same day (`b1d/SPEC.md` section 9).

## The review, verbatim
**(a) Verdict**

The harness is very good at stopping false claims and poor at producing versions: it has scored two, and the second gained two rows, both calibration rows. As organised, I don't expect it to raise the score quickly, because ideas must be nearly proven before a scored run can teach anything.

**What I counted**

- **Commits since 19 Dec:** 1,241 without merges, 1,230 distinct titles, sorted by keyword. I checked samples by eye, so shares may be off by several points.

| Work | Share |
|---|---|
| Benchmark, solvers, standard models | 54% |
| Ideas, derivations and screens for the next rule | 29% |
| Restart notes, CI, rules, other | 10% |
| Solving and scoring our own rule | 4% |
| Our own turbulence simulation (stopped before production) | 3% |

- The benchmark work was needed, but it can't move our score. The only gain came from the rough-wall work: at most 99 commits (8%) mention it.
- **Screens:** 974 logged, in 74 entries. 33 entries carry a word such as "failed" or "killed".
- **Direction:** six decisions between 06:01 and 14:52 UTC today. The sixth was refused, and no version 2 exists.

**(b) Five changes, most valuable first**

**1. Let honest, imperfect versions be scored.**
- *Evidence:* the judge called fitting all the shear data with the misfit declared "honest as a choice of data". It stayed barred by the project's own stop rules and by the rule to name what broke first. That is stricter than honesty needs.
- There is also a loose end. SPEC's stop after three versions without gain (`b1d/SPEC.md:404`) can't fire if nothing is scored.
- *Change:* add to SPEC section 9, Entry (line 361): "A *test version* may be scored once if its equations, constants, calibration flows, known failures and predictions by family are frozen first. The judge rules on honesty, not on likely success. It counts as a version and is never called our rule. At most three, then review."
- *Cost:* each score teaches us more about the rows, so later passes prove less.
- *Risk:* this comes after the misfit was known and could look like a rescue. You should decide it, not the coordinator. Freezing, the two final-check rows and the sealed set stay untouched.

**2. Choose targets by reachable rows.**
- *Evidence:* most of today's direction work aimed at rotation and curvature: 27 rows, of which the six models in the table pass two between them.
- Annulus, Couette-Poiseuille and supersonic flow hold 35 rows. Version 1 passes 7; the best model in each family adds up to 17. Across all wall rows that sum is 49 of 110, against our 31.
- I found no page outside the run folders listing which rows are close to passing.
- *Change:* one table per scored version, by family: passed, within twice the limit, far off, best other model. Every direction decision must cite it.
- *Risk:* tuning to near misses. The table may choose a flow family, never a constant or a formula.

**3. Split the coordinator's job.**
- *Evidence:* one session proposes physics, chooses direction, can change the benchmark, briefs the judge, merges, and holds your authority. Its own pages record a false premise about the standard models that had shelved a promising idea, and three errors in the sixth decision.
- *Change:* add a "direction lead" in `lines.md`. It owns the target table and proposes one direction at a time. The coordinator runs operations and can't propose physics. A direction stands for a set time unless its own stop rule fires.
- *Cost:* one more session and some handover.

**4. Close the gaps in today's split between making and testing ideas.** The split is right: ten ideas were listed at 15:07 and dead by 15:11, ten more took eight minutes. It can still be got round:
- Growers must not read past failures, yet `turbmom-grower.md:17` sends them to `what_a_rule_needs.md`, whose first section is "What each idea broke". Give them only its section 2.
- Growers can open every file; only the wording stops them. Give them a folder of allowed files.
- Seeders have web tools only, but the project instructions were loaded into my prompt and probably into theirs. Check this before round one.
- The coordinator writes the disguised controls. Someone outside the round should.
- Success is "a card reaches a judge". Add "a version is scored".

**5. Cap the paperwork per idea.**
- *Evidence:* 158 judge reports were added since 19 Dec, about 50 of them on our own rule. The simulation plan alone went through four gates and never reached production.
- *Change:* in `orchestration.md`, at most two gate rounds per plan; then run it, shrink it or drop it.
- *Risk:* a flawed plan is dropped too early. That is cheaper than a fifth round.

**(c) Delete**

- `orchestration.md:114`, "starts nothing the owner has not approved": contradicts the coordinator's full authority.
- `lines.md:21-23` (benched foundations, "line leads") and its test-ladder section, which predates the 1-D benchmark.
- `goal.md`, the old zero-constant rulings: move to history.
- `goal.md:37-43` asks for checks that `SPEC.md:398` forbids before a full pass. Keep one.
- The referee rule (`orchestration.md:59`): no referee report is on file since 21 Dec, although version 1r was frozen. Use it or drop it.
- The daily strategy review (`lines.md:110`): last written 21 Dec. Revive it as the table in change 2.
- Merge scout and inventor into the idea-round roles.

A coordinator reading the main governing pages faces about 39,000 words. Aim for 5,000, with the rest looked up when needed.

**(d) Leave alone**

Freezing before solving, scoring once, the sealed set and two final-check rows, no fitting to scored rows, the independent judge, second solver codes, the row guard, and publishing failures.

**(e) What you should hear, and what I didn't check**

- The team's own page puts a full pass at about 2% for all open routes together. "100% of rows" is not a realistic near-term target.
- "32 against 29" flatters us. Outside its calibration flows our rule passes 11 of 52; Spalart-Allmaras passes 14.
- 67 of the 106 wall-row limits are floors the project chose, not limits stated by sources. I don't suggest loosening them.
- *Not checked:* score files and everything in the run folders, including the diagnosis of version 1; hours or money spent; the physics; unmerged branches; most judge reports beyond their verdict lines. I ran no solver or test and changed nothing in the repository. Two small counting files of mine (`rv_log.txt`, `rv_cls.py`) are in the top level of the shared scratchpad, not in a folder of their own as you asked.
