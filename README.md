# RoboLabs

A sourced directory of **robot research labs, industry research teams, startups
and robotics companies**. Start with the [organization directory](DIRECTORY.md),
or use the [structured list](data/organizations.json) to filter it yourself.

RoboLabs supports RoboGoGoGo's mission: **robot recursive self-improvement (RSI)
and general robot intelligence across tasks, environments, sensors and robot
bodies**. It helps us find methods, research groups and platform ecosystems to
study. The directory covers generalist policies, learning from experience,
transfer, world models, manipulation, locomotion and planning/control.

## Browse

- [University labs, groups and centers](DIRECTORY.md#university-labs-groups-and-centers)
- [Research institutes and their robotics programs](DIRECTORY.md#research-institutes-and-their-robotics-programs)
- [Industry and open robotics research teams](DIRECTORY.md#industry-and-open-robotics-research-teams)
- [Robotics startups and companies](DIRECTORY.md#robotics-startups-and-companies)
- [Data and field definitions](data/README.md)

The first review is dated **2026-12-02**. This is a selective global starter list,
not an exhaustive census or a ranking. Academic entries include both individual
labs and larger university centers. Industry entries include open software teams,
research programs and mature companies; listing a company does not assert that
it is an independent startup or at a particular funding stage. Affiliations can
overlap, so directory entries are not a count of independent legal entities.

## How to use the evidence

Each entry links its official website and the primary source used for its short
focus description. **Mission relevance is our interpretation**, separate from
what the organization says it works on. Tags are discovery aids, not capability
scores. A robot demo, general-purpose ambition, adaptation result or experience
learning system does not by itself establish robot AGI or recursive improvement.

This review screened official overviews and selected source excerpts. It is not
a full reading of each group's papers, a code audit or independent reproduction.
Entries marked **excerpt** have more limited inspection, documented in JSON.
No claim about source-code availability, data licensing, reproducibility or
production reliability should be inferred from inclusion.

For deeper follow-up, select a concrete method or artifact, inspect its paper,
code and data terms, then test acquisition, retention, held-out transfer and
whether prior experience improves later learning. Keep those experiment records
in the research and training repositories. This directory provides the leads.

## Update locally

Edit `data/organizations.json`, then regenerate and validate the directory:

```sh
python3 scripts/build_directory.py
python3 scripts/build_directory.py --check
```

The check is offline. It validates the directory structure, links' syntax and
Markdown synchronization; it does not recheck remote availability. When adding
or reviewing an entry, inspect an official lab, institutional, documentation or
company research page, update its source date and record inspection limits.
Keep summaries factual and brief; distinguish source claims from our research
interest. Do not copy marketing superlatives or infer current affiliations from
old papers. Do not add GitHub Actions workflows.

Example: find entries tagged for world models without installing dependencies:

```sh
python3 - <<'PY'
import json
from pathlib import Path
entries = json.loads(Path('data/organizations.json').read_text())['organizations']
for entry in entries:
    if 'world-models' in entry['tags']:
        print(entry['name'], entry['homepage'])
PY
```

Within the [RoboGoGoGo workspace](https://github.com/RoboGoGoGo/robogogogo-micro-repo),
RoboGoGoGo runs and inspects robots, RoboPolicy trains and evaluates policies,
RoboAgent coordinates improvement experiments, and RoboGoGoGo Papers holds
literature reviews and manuscripts. RoboLabs maintains this organization map.
