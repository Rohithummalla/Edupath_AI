| Test | Input | Expected |
|---|---|---|
| marks 0 | valid profile | no negative score |
| marks 100 | valid profile | valid profile |
| marks 101 API | invalid | validation error |
| after 10th | profile | only after-10th course list |
| budget below fees | low budget | above-budget explanation |
| invalid course id | API | 404 |
| no interests | profile | recommender still runs |
| Telugu language | UI | Telugu labels |
