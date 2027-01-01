# Public GitHub statistics

Updated **2027-01-01 UTC** from GitHub's REST and GraphQL APIs.

| Metric | Count |
| :--- | ---: |
| Public repositories owned by Pyrexus | 29 |
| Stars on owned public repositories | 27 |
| Forks of owned public repositories | 1 |
| Public authored pull requests, all time | 225 |
| Merged public authored pull requests, all time | 198 |

## Most-used primary languages

Each public repository with a primary language contributes one observation. The profile repository is excluded. These percentages describe project distribution, not source-code byte shares or individual authorship.

| Language | Public repositories | Share |
| :--- | ---: | ---: |
| TypeScript | 9 | 36.0% |
| Python | 8 | 32.0% |
| JavaScript | 3 | 12.0% |
| Kotlin | 3 | 12.0% |
| HTML | 2 | 8.0% |

## Public contribution activity

Period: **2026-01-02 through 2027-01-01**, in UTC.

**2,138 public contributions** across **96 active days**.

| Type | Count |
| :--- | ---: |
| Commits | 1884 |
| Pull Requests | 225 |
| Repositories | 29 |

## Methodology

Repository metrics use the public user-repositories endpoint with an explicit public-visibility filter. PR counts use `author:Pyrexus is:pr is:public`, plus `is:merged` for merged PRs. Organization repository stars are not attributed to the profile owner.

The calendar is rebuilt from GitHub's dated commit, pull-request, issue, review, and repository contribution records. A record is accepted only when `isRestricted` is false and its repository's `isPrivate` field is false. Restricted records and aggregate restricted counts are never stored. Commit counts come from GitHub's `commitCount`; other contribution records count once each. Monthly queries and connection pagination prevent silent truncation. GitHub determines contribution eligibility and attribution.

The static graph and the snake share the same 365-day public-only data. Cell intensity uses quartiles of positive daily public counts. GitHub's combined profile calendar may differ. The generated assets are committed to this repository and remain available if an API request or workflow later fails.

[Full public JSON](profile.json) · [Profile](../README.md) · [Maintenance](../docs/MAINTENANCE.md)
