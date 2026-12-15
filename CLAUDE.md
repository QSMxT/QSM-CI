This repository is about benchmarking QSM pipelines and making them publicly available including a results leaderboard.

At the start of reading this repo, ensure to read the README.md. 

Before getting into any new task, ensure:

 - Different approaches have been considered and communicated to the user, if there are any reasonable ones.
 - To offer to spin up an agent to complete the task, if it is a well-defined and constrained one. 
 - Do not do decide to do git commits, pushes, PRs, etc. on your own unless the user has specifically approved their use for the specific task. 
 - If the task involves changing the website or something the user could test themselves, particularly if it's something that's difficult for you to automatically test (e.g. UI stuff), ensure the site is running locally at the completion of the task, and give the user a link or specific instructions to test what they should test.
 - Algorithm details (defaults and why, deviations from the original, measurements) are documented in QSM.rs's code docs. QSM-CI's user docs and method READMEs say what an entry runs and link there; they don't repeat port details.

## Rules for changes here

- Public names: acquisitions and datasets use site-numbered ids (`siteN-model`, e.g. `s002001-site1-achieva-bridge-run1`). Never put an institution name or a site's location in an id, label, file name, page, issue or PR, and don't name an institution as a data provider; credit the people who shared the data.
- Merging to `main` can start a full rescore that occupies the organisation's runners for about a day. Put `[skip score]` in the squash commit message unless a rescore is wanted. Even then, a rescore still owed from a cancelled run (`pending_full` in `results/scoring-state.json`) starts on the next push: read the score plan log after every merge.
- After a scoring run publishes, run the stale-tuned check: `python3 scripts/prune_stale_tuned.py --check` on a clean checkout of `origin/main`.
