# Studies

Studies are groups of simulations which change one or two parameters
in order to see their effect on vehicle (or simulation) performance.
For example:

- A mass sweep simulates vehicles with a range of masses to evaluate laptime sensitivity
- A cell comparison simulates different cells to find which gives the best performance
- A solver comparison simulates the same vehicle using different solvers to compare their accuracy

Studies are defined in yaml files in the `sims/studies` directory.
These files contain:

- Baseline settings for the simulation
- Lists of values for swept parameters
- Definitions of plots to visualise the results

## Running a study

Studies can be run using the `usmlap study` command.

```sh
usmlap study ./sims/studies/my_study.yaml
```

Use `usmlap study --help` for more information.
