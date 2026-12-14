# Step 12: Write and add

**Question:** Write the routine files, check them and add them to the bank.

## Where to write

Write into a local clone of the repository `ErikHuuskonen/thinking-routines` (the folder that contains
`.claude-plugin/` and `tools/build_index.py`), never into the installed plugin copy under `~/.claude/plugins/`.
If no clone is in reach, ask the user for its path, or offer to clone it.

## Files

1. **Name:** short, lowercase, hyphens, says what the routine does (`pre-mortem`, `steelman`). Not a common command name.
2. `skills/<name>/SKILL.md` from `templates/SKILL_TEMPLATE.md`:
   - keep `disable-model-invocation`, `allowed-tools`, `argument-hint` and the run line exactly as in the template;
   - `description` = the "use when" from step 4, max ~200 characters;
   - `## Purpose` from step 2, `## When not to use` from step 4, `## Input` = what must be known about the problem,
     `## Steps` from steps 6–8, `## Output` from step 9;
   - a step is its line plus at most two sub-lines; longer guidance goes to `steps/NN-<slug>.md`
     (from `templates/STEP_TEMPLATE.md`), linked with `→`.
3. `skills/<name>/SOURCE.md` from `templates/SOURCE_TEMPLATE.md`: the source from step 1, and under
   *Interpretations* every inferred move (step 5) and every change made in steps 10–11.
4. **Copyright:** the repo is public. Own words only; at most a short quotation with its location.

## Check and publish

1. `python3 tools/build_index.py`: fix every error until it reports 0 errors.
2. `claude plugin validate .` if the CLI is available.
3. Show the routine to the user before committing if step 5 has many inferred moves or step 10 needed rounds.
4. Bump the minor `version` in `.claude-plugin/plugin.json`, commit to `main` as `routine: <name>`, push.
5. Tell the user to update the installed plugin:
   `claude plugin marketplace update thinking-routines` and `claude plugin update thinking-routines@thinking-routines`.
