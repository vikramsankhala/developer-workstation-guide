# Laboratory 21: Research reproducibility and data management

Make a result rebuildable by someone else: data validated, steps scripted, versions recorded, provenance kept.

**Time:** about 6 hours  
**Environment:** Labs\Reproducibility\.venv

## The case

A reviewer asks the studio to reproduce a figure from eight months ago. The author has left and the folder is called final_v7_really.

## You will be able to

- Validate data against a schema
- Fingerprint inputs and outputs
- Orchestrate steps
- Package results with metadata

## Worked laboratory

File: [`reproduce.py`](reproduce.py)

Output from the Linux test run:

```text
{'input_sha256': 'ea27de160657c76b', 'n': 3, 'mean': 66.67}
bad data rejected
```

A result file with an input fingerprint, three rows and mean 66.67, and a rejected out-of-range score.

**Prompt for an AI coding assistant**

```text
Add a verify mode to reproduce.py that recomputes the result and fails if the input hash or any number differs. Show it catching a one-character edit to the data.
```

**Verify:** Running twice on unchanged data must give an identical result file.

## Costs

### Free

- pytest, Hypothesis, pandera, Optuna, DVC, MLflow, Prefect, Dagster, Frictionless, RO-Crate, Git LFS, DataLad, Aim, ClearML open source, Ray Tune, Snakemake, Nextflow, Kedro, Airflow, Great Expectations, Docker Engine

### Free tier or free with conditions

- ClearML hosted Community (up to 3 users)
- Docker Desktop free for personal use, education, non-commercial open source and small businesses
- GitHub Free with limited Git LFS and Actions quotas

### Paid options

- Docker Pro, Team and Business for organisations above the free-use limits
- ClearML Pro from USD 15 per user a month plus usage
- Prefect Cloud, Dagster+ and managed Airflow
- Cloud storage for data versions

## Software tutorials

### Free

#### pytest

*Lite · Python wheel*

**Case.** Guard the marking rule with tests.

File: [`tools/case_pytest.py`](tools/case_pytest.py)

```python
open("test_mark.py","w").write("import pytest\ndef grade(s):\n    if not 0<=s<=100: raise ValueError\n    return 'pass' if s>=40 else 'resit'\n@pytest.mark.parametrize('s,g',[(40,'pass'),(39,'resit')])\ndef test_b(s,g): assert grade(s)==g\ndef test_bad():\n    with pytest.raises(ValueError): grade(101)\n")
import pytest; print(int(pytest.main(["-q","-p","no:cacheprovider","test_mark.py"])))
```

Output from the Linux test run:

```text
...                                                                      [100%]
3 passed in 0.21s
0
```

**Check.** Boundary cases pass and exit code is 0.

#### hypothesis

*Lite · Python wheel*

**Case.** Find an input nobody thought of.

File: [`tools/case_hypothesis.py`](tools/case_hypothesis.py)

```python
from hypothesis import given, strategies as st, settings
@settings(max_examples=200, deadline=None)
@given(st.lists(st.integers(0,100),min_size=1))
def t(xs): assert min(xs) <= sum(xs)/len(xs) <= max(xs)
t(); print("property held")
```

Output from the Linux test run:

```text
property held
```

**Check.** 200 generated cases satisfy the property.

#### pandera

*Lite · Python wheel*

**Case.** Reject a register with duplicate roll numbers.

File: [`tools/case_pandera.py`](tools/case_pandera.py)

```python
import pandas as pd, pandera.pandas as pa
s=pa.DataFrameSchema({"roll":pa.Column(int,unique=True)})
try: s.validate(pd.DataFrame({"roll":[1,1]}))
except pa.errors.SchemaError as e: print("rejected")
```

Output from the Linux test run:

```text
rejected
```

**Check.** Duplicates are rejected.

#### optuna

*Lite · Python wheel*

**Case.** Tune a threshold without hand-guessing.

File: [`tools/case_optuna.py`](tools/case_optuna.py)

```python
import optuna
optuna.logging.set_verbosity(optuna.logging.WARNING)
s=optuna.create_study(sampler=optuna.samplers.TPESampler(seed=1))
s.optimize(lambda t:(t.suggest_float("x",0,1)-0.3)**2, n_trials=60)
print(round(s.best_params["x"],1))
```

Output from the Linux test run:

```text
0.3
```

**Check.** The best value is near 0.3.

#### dvc

*Lite · Python wheel*

**Case.** Version a 500 MB recording set beside the code.

PowerShell, not run:

```powershell
dvc init
dvc add data\recordings
git add data\recordings.dvc .gitignore
dvc remote add -d store E:\dvcstore
dvc push
```

**Check.** A fresh clone plus dvc pull restores identical files.

**Cost and limits.** DVC is free; remote storage may cost money.

#### mlflow

*Full · Python wheel*

**Case.** Keep the model that went live traceable.

Steps, not run:

1. Log parameters, metrics, code version and the data hash in each run.
2. Register the chosen model with a version note.
3. Reload it by version and score a fixed sample.

**Check.** Reloaded predictions match the logged ones.

#### prefect

*Full · Python wheel*

**Case.** The weekly report should retry a flaky download.

Steps, not run:

1. Decorate fetch and build functions with @task and the pipeline with @flow.
2. Set retries and a delay on fetch.
3. Run locally and view the run history.

**Check.** A forced failure retries and then fails loudly.

#### dagster

*Full · Python wheel*

**Case.** Show which tables a dashboard depends on.

Steps, not run:

1. Define assets for raw, clean and summary data.
2. Add an asset check on row counts.
3. Materialise in the local UI.

**Check.** A failed check blocks downstream trust.

#### frictionless

*Full · Python wheel*

**Case.** Describe a CSV so others read it correctly.

File: [`tools/case_frictionless.py`](tools/case_frictionless.py)

```python
import pandas as pd
from frictionless import describe
pd.DataFrame({"id":[1,2],"date":["2026-12-01","2026-12-02"]}).to_csv("d.csv",index=False)
print([(f.name,f.type) for f in describe("d.csv").schema.fields])
```

Output from the Linux test run:

```text
[('id', 'integer'), ('date', 'date')]
```

**Check.** id is integer and date is date.

#### rocrate

*Full · Python wheel*

**Case.** Package the figure, data and script for the reviewer.

File: [`tools/case_rocrate.py`](tools/case_rocrate.py)

```python
from rocrate.rocrate import ROCrate
open("fig.txt","w").write("figure")
c=ROCrate(); c.name="Figure 3 package"; c.add_file("fig.txt"); c.write("crate")
import os; print(sorted(os.listdir("crate")))
```

Output from the Linux test run:

```text
['fig.txt', 'ro-crate-metadata.json']
```

**Check.** The folder holds the file and a metadata JSON-LD document.

#### DataLad

*Manual / server / web*

**Case.** Share a dataset with full history.

Steps, not run:

1. Create a dataset with datalad create.
2. Add files with datalad save and a message.
3. Record a processing command with datalad run.

**Check.** datalad rerun reproduces the output.

#### Aim

*Manual / server / web*

**Case.** Compare 40 training runs visually.

Steps, not run:

1. Add an Aim Run object and track metrics per step.
2. Start the local UI.
3. Filter runs by a parameter.

**Check.** The best run's settings can be recovered.

**Cost and limits.** Check current platform support on Windows.

#### Ray Tune

*Manual / server / web*

**Case.** Search settings on several cores.

Steps, not run:

1. Define a trainable that reports a metric.
2. Set a search space and number of samples.
3. Limit concurrency to what the laptop can hold.

**Check.** Best trial is rerun once to confirm.

#### Snakemake

*Manual / server / web*

**Case.** Rebuild only what changed.

Steps, not run:

1. Write rules with input, output and shell or script.
2. Run snakemake -n for a dry run, then with --cores 2.
3. Touch one input and rerun.

**Check.** Only downstream rules rerun.

**Cost and limits.** Linux or WSL is smoothest.

#### Nextflow

*Manual / server / web*

**Case.** A genomics pipeline must run on laptop and cluster.

Steps, not run:

1. Write processes with declared inputs and outputs.
2. Pin containers per process.
3. Run with -resume after a forced failure.

**Check.** Completed steps are reused.

**Cost and limits.** Runs on Linux or WSL.

#### Kedro

*Manual / server / web*

**Case.** Turn a notebook into a structured project.

Steps, not run:

1. Create a starter project.
2. Move steps into nodes and data into the catalog.
3. Run kedro run.

**Check.** No absolute personal paths remain.

#### Airflow

*Manual / server / web*

**Case.** Nightly jobs with dependencies and alerts.

Steps, not run:

1. Use the documented container setup.
2. Write a DAG with two tasks and a schedule.
3. Force a failure and check the alert.

**Check.** Backfill of one date gives the same output.

**Cost and limits.** Heavy for one laptop; managed services are paid.

#### Great Expectations

*Manual / server / web*

**Case.** Data quality report for a monthly feed.

Steps, not run:

1. Define expectations on nulls, ranges and row counts.
2. Validate a good and a bad batch.
3. Publish the data docs.

**Check.** The bad batch fails for the stated reason.

### Free tier

#### Git LFS

*Manual / server / web*

**Case.** A few large design files must live with the repository.

PowerShell, not run:

```powershell
git lfs install
git lfs track "*.psd"
git add .gitattributes
```

**Check.** git lfs ls-files lists the tracked file.

**Cost and limits.** The tool is free; hosts meter storage and bandwidth.

#### ClearML

*Manual / server / web*

**Case.** A three-person team wants shared experiment tracking.

Steps, not run:

1. Choose hosted Community or self-host.
2. Add Task.init to the training script.
3. Run and compare two experiments.

**Check.** Another team member sees both runs.

**Cost and limits.** Free limits apply to hosted use; larger teams pay.

#### Docker

*Manual / server / web*

**Case.** The reviewer should run the analysis with one command.

PowerShell, not run:

```powershell
docker build -t figure3 .
docker run --rm -v "${PWD}\out:/app/out" figure3
```

**Check.** The output hash equals the published one.

**Cost and limits.** Docker Engine is open source; Docker Desktop is free only within its licence conditions.

## Pitfalls

- Unpinned dependencies
- Manual steps not written down
- Large or personal data committed to Git

## Checkpoint

1. What does the hash prove?
2. Why a schema?
3. Is code enough to reproduce?

<details><summary>Answers</summary>

1. That the input file is the same bytes.
2. To stop bad data before it becomes a bad figure.
3. No; you also need data, environment and parameters.

</details>
