# Sealed held-out vault

Held-out targets that no research session can see until a rule is frozen, so neither a session nor the
self-improving loop can fit them. Tool: [`tools/vault.py`](../../../tools/vault.py); tests:
[`tests/test_vault.py`](../../../tests/test_vault.py). Standard library only.

The design is commit-reveal. The repository holds only a hash of each target. The plaintext (band, source and a
random salt) stays outside the repository until a frozen rule is ready to be scored.

## Rules

1. **Only the parent seals**, and seals each vault once. `seal` refuses a name that already has a commit file or a
   revealed file. The parent stores the printed plaintext in the owner's Drive (folder "turbmom papers", file
   `vault_<name>_plaintext.json`) and commits `<name>.commit.json` **in one commit, never edited afterwards**.
   `reveal` checks that the commit file has exactly one commit in its history.
2. **Reveal only after the rule's reservation is committed.** `reveal --freeze reports/turbmom_results/RNN.md`
   refuses if that file has no commit in git history, or has uncommitted edits. It records the reservation's
   commit SHA (latest and first) and commit date in `<name>.revealed.json`. The frozen rule, its constants and its
   pass criterion must all be in that reservation. The reservation names the vault it will be scored on, and the
   judge GATE checks that.
3. **The first reveal date is permanent.** `reveal` refuses if a revealed file exists. Never delete or rewrite a
   revealed file. If a reveal was wrong, record a disclosed amendment beside it; do not reveal again.
4. **A revealed vault is never reused as blind.** Once revealed, its targets count as SEEN for every later rule. Later
   scores on it are labelled post hoc in the result, and they never enter a held-out pass count. Fresh blind tests
   need a fresh vault.
5. **Any hash mismatch fails loudly** and nothing is written. This covers a changed band, source, salt, row,
   quantity or units, or a dropped or added target. Do not "fix" a mismatch by editing either file: report it to the
   owner.
6. Sessions never receive the plaintext before the reveal. Do not put a vault's bands into a launch prompt, a
   derivation or a data README while the vault is sealed. A data directory for a vault target is committed only after
   the reveal.
7. **What gets sealed** follows `turbmom-find-target`: a citable source, a band that states measurement spread
   separately from set-up sensitivity, and units. The plaintext `source` field carries the full citation.

## Commands

```sh
python tools/vault.py seal   <name> <targets.json> [--plaintext-out /outside/the/repo/plain.json]
python tools/vault.py reveal <name> <plaintext.json> --freeze reports/turbmom_results/RNN.md
python tools/vault.py verify <name>     # anyone can re-check a revealed vault against its hashes
python tools/vault.py score  <name> <rule-results.json> [--json]
python tools/vault.py status
```

## Formats

`targets.json` (input to `seal`, kept outside the repository):

```json
{"targets": [
  {"row": "backward-facing step", "quantity": "x_r/H", "units": "-", "value_band": [6.0, 6.6],
   "source": "full citation; how the band was formed"}
]}
```

`<name>.commit.json` (committed): `name`, `sealed` (date), `scheme`, and per target `row`, `quantity`, `units` and
`sha256`. The hash is SHA-256 over the canonical JSON (keys sorted, separators `,` `:`, UTF-8, no ASCII escaping) of
`{row, quantity, units, value_band, source, salt}`, with `value_band` as two floats and `salt` as 32 random hex
characters per target. Row, quantity and units are hashed as well as the band, source and salt. Without that, one
row's band could be swapped onto another row after sealing.

`<name>.revealed.json` (committed by the reveal): the plaintext targets with their salts, plus `seal_commit`,
`first_reveal`, `reservation`, `reservation_commit`, `reservation_first_commit`, `reservation_commit_date` and
`"blind": false`.

`rule-results.json` (input to `score`): `{"rule": "...", "commit": "<sha of the frozen rule>", "predictions": [...]}`.
Each prediction is `{"row", "quantity", "value"}`. A dict `{"row | quantity": value}` is also accepted. A missing
prediction or a `null` value counts as failed (cannot run), as in the progress bar. Band edges count as inside.

## Vaults

| Vault | Sealed | Targets | State |
|---|---|---|---|
| `heldout1` | 2026-12-11 | 9: plane channel U_b+ at two Reynolds numbers; radial free jet spreading; radial wall jet growth; asymptotic suction boundary layer (Re_theta at two suction ratios, H12); sink-flow boundary layer C_f at two acceleration parameters | SEALED (blind) |

The plaintext and the sourcing notes are in the owner's Drive folder "turbmom papers" (`vault_heldout1_plaintext.json`,
`vault_heldout1_notes.md`). The sources are added to the paper register at the reveal, not before. Two rows rest on a
single laboratory with an assumed band, and four rows need solver set-ups that do not exist yet (a radial wall-jet
march; a boundary-layer march with wall suction): a rule that cannot run a row scores it as failed. A reservation
that names this vault states which rows it can run before the reveal. `python tools/vault.py status` lists vaults.
