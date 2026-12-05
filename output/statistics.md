# Public GitHub statistics

Updated **2026-12-05 UTC** from GitHub's REST and GraphQL APIs.

| Metric | Count |
| :--- | ---: |
| Public repositories owned by Pyrexus | 21 |
| Stars on owned public repositories | 3 |
| Forks of owned public repositories | 1 |
| Public authored pull requests, all time | 130 |
| Merged public authored pull requests, all time | 118 |

## Most-used primary languages

Each public repository with a primary language contributes one observation. The profile repository is excluded. These percentages describe project distribution, not source-code byte shares or individual authorship.

| Language | Public repositories | Share |
| :--- | ---: | ---: |
| TypeScript | 7 | 36.8% |
| Python | 6 | 31.6% |
| JavaScript | 3 | 15.8% |
| HTML | 2 | 10.5% |
| Kotlin | 1 | 5.3% |

## Public contribution activity

Period: **2025-12-06 through 2026-12-05**, in UTC.

**1,232 public contributions** across **69 active days**.

| Type | Count |
| :--- | ---: |
| Commits | 1081 |
| Pull Requests | 130 |
| Repositories | 21 |

## Methodology

Repository metrics use the public user-repositories endpoint with an explicit public-visibility filter. PR counts use `author:Pyrexus is:pr is:public`, plus `is:merged` for merged PRs. Organization repository stars are not attributed to the profile owner.

The calendar is rebuilt from GitHub's dated commit, pull-request, issue, review, and repository contribution records. A record is accepted only when `isRestricted` is false and its repository's `isPrivate` field is false. Restricted records and aggregate restricted counts are never stored. Commit counts come from GitHub's `commitCount`; other contribution records count once each. Monthly queries and connection pagination prevent silent truncation. GitHub determines contribution eligibility and attribution.

The static graph and the snake share the same 365-day public-only data. Cell intensity uses quartiles of positive daily public counts. GitHub's combined profile calendar may differ. The generated assets are committed to this repository and remain available if an API request or workflow later fails.

[Full public JSON](profile.json) · [Profile](../README.md) · [Maintenance](../docs/MAINTENANCE.md)
