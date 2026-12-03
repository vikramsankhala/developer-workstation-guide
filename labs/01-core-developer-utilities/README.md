# Laboratory 01: Core developer utilities

Every other laboratory stands on these seventeen tools. They fetch code, search it, shape data, build binaries and record what changed.

**Time:** about 3 hours  
**Environment:** none (Scoop and system tools)

## The case

Priya joins Meridian Ghat Studio on a Monday. By Friday she must clone a course repository, find every outdated date in it, query 40,000 attendance rows and ship a clean commit, all from PowerShell.

## You will be able to

- Install and version-pin command-line tools with Scoop and uv
- Search a repository and reshape JSON without opening an editor
- Query CSV files with SQL in DuckDB and SQLite
- Record work in Git and publish it with GitHub CLI

## Worked laboratory

File: [`day_one.ps1`](day_one.ps1)

This PowerShell listing has not been run.

ripgrep prints the line holding Ravi. DuckDB shows batch A with 2 present of 2 and batch B with 0 of 1. The log shows one commit.

**Prompt for an AI coding assistant**

```text
Read day_one.ps1. Add a step that fails loudly if attendance.csv has a duplicate id. Show the failing run on a bad file before the passing run on the good file.
```

**Verify:** Add a second row with id 1, run the script, and confirm it stops with a non-zero exit code.

## Costs

### Free

- Git, uv, Node.js, pnpm, 7-Zip, jq, ripgrep, fd, fzf, Ruff, SQLite, DuckDB, CMake, Ninja, Pandoc, VS Code

### Free tier or free with conditions

- GitHub (used through gh): free plan with unlimited repositories and a monthly Actions allowance for private repositories

### Paid options

- GitHub Pro and Team for more Actions minutes
- GitHub Copilot paid plans (a free level exists; check vendor terms)
- Managed database services when SQLite or DuckDB is no longer enough

## Software tutorials

### Free

#### uv

*Lite · Scoop*

**Case.** Two trainers need the same Python packages for Thursday's class.

PowerShell, not run:

```powershell
uv venv .venv
uv pip install --python .venv\Scripts\python.exe pandas==2.*
uv pip freeze --python .venv\Scripts\python.exe | Set-Content requirements.lock.txt
```

**Check.** A second machine installing from the lock file reports identical versions.

#### nodejs-lts

*Lite · Scoop*

**Case.** The enrolment form needs a five-line script that validates phone numbers.

PowerShell, not run:

```powershell
'const ok=/^[6-9]\d{9}$/.test(process.argv[2]); console.log(ok?"valid":"invalid")' | Set-Content check.js
node check.js 9812345678
```

**Check.** Output is valid; an eight-digit number prints invalid.

#### pnpm

*Lite · Scoop*

**Case.** Five small course websites on one laptop are filling the disk with repeated packages.

PowerShell, not run:

```powershell
pnpm init
pnpm add nanoid
pnpm store path
```

**Check.** pnpm-lock.yaml appears and a second project reuses the shared store.

#### 7zip

*Lite · Scoop*

**Case.** A trainer sends 600 photos that must travel as one password-protected archive.

PowerShell, not run:

```powershell
7z a -p -mhe=on workshop.7z .\photos\*
7z t workshop.7z
```

**Check.** The test command reports Everything is Ok after the password prompt.

**Cost and limits.** Typing the password at the prompt keeps it out of shell history.

#### jq

*Lite · Scoop*

**Case.** The learning portal exports quiz results as nested JSON; the director wants only failed attempts.

PowerShell, not run:

```powershell
'[{"s":"Asha","score":81},{"s":"Ravi","score":38}]' | Set-Content r.json
jq -r ".[] | select(.score < 40) | .s" r.json
```

**Check.** Only Ravi is printed.

#### ripgrep

*Lite · Scoop*

**Case.** The studio renamed a course and old mentions hide across 300 Markdown files.

PowerShell, not run:

```powershell
rg -n -i "data boot ?camp" --glob "*.md"
rg -l -i "data boot ?camp" | Measure-Object -Line
```

**Check.** Each hit shows file and line; after the edit the count is zero.

#### fd

*Lite · Scoop*

**Case.** Someone saved a 2 GB raw video inside the Git folder.

PowerShell, not run:

```powershell
fd -e mp4 -e mov --size +500m
```

**Check.** The oversized file is listed with its relative path, ready to move out.

#### fzf

*Lite · Scoop*

**Case.** Priya cannot remember which of 80 lesson files covers joins.

PowerShell, not run:

```powershell
fd -e md | fzf --preview "type {}"
```

**Check.** Typing join narrows the list and Enter prints the chosen path.

#### ruff

*Lite · Scoop*

**Case.** A student's script has unused imports and mixed formatting before code review.

PowerShell, not run:

```powershell
"import os, sys`nprint( 'hi' )" | Set-Content messy.py
ruff check messy.py --fix
ruff format messy.py
```

**Check.** ruff check now reports All checks passed.

#### sqlite

*Lite · Scoop*

**Case.** The library desk needs a tiny record of which student holds which tablet.

PowerShell, not run:

```powershell
sqlite3 loans.db "create table loan(tablet text primary key, student text not null);"
sqlite3 loans.db "insert into loan values('T-07','Asha'); select * from loan;"
```

**Check.** Inserting T-07 a second time fails with a uniqueness error.

#### duckdb

*Lite · Scoop*

**Case.** Finance asks for monthly fee totals from twelve CSV exports.

PowerShell, not run:

```powershell
duckdb -c "SELECT strftime(paid_on,'%Y-%m') m, SUM(amount) FROM read_csv_auto('fees_*.csv') GROUP BY m ORDER BY m"
```

**Check.** The sum across months equals the sum of the source files.

#### cmake

*Lite · Scoop*

**Case.** An electronics intern shares C code that must build on two different laptops.

Steps, not run:

1. Write CMakeLists.txt with cmake_minimum_required, project and add_executable(blink main.c).
2. Run cmake -S . -B build -G Ninja.
3. Run cmake --build build.

**Check.** The build folder holds the executable and the source folder stays clean.

**Cost and limits.** A C compiler must be installed separately.

#### ninja

*Lite · Scoop*

**Case.** Rebuilding the intern's project after a one-line change is slow with the old build files.

PowerShell, not run:

```powershell
cmake -S . -B build -G Ninja
cmake --build build
cmake --build build
```

**Check.** The second build reports no work to do.

#### pandoc

*Lite · Scoop*

**Case.** A Markdown handout must reach a school that only accepts Word files.

PowerShell, not run:

```powershell
"# Lab safety`n`n- Unplug before rewiring" | Set-Content safety.md
pandoc safety.md -o safety.docx
```

**Check.** The Word file opens with a real heading style and a bulleted list.

#### git

*Lite · Scoop*

**Case.** A well-meant edit removed an entire assessment section.

PowerShell, not run:

```powershell
git log --oneline -- assessment.md
git diff HEAD~1 -- assessment.md
git restore --source HEAD~1 -- assessment.md
```

**Check.** git diff against the older commit is now empty for that file.

#### vscode

*Lite · Scoop*

**Case.** Three authors keep breaking each other's indentation.

Steps, not run:

1. Add .editorconfig and .vscode/extensions.json to the repository.
2. Select the lab interpreter with the command Python: Select Interpreter.
3. Turn on format on save with the Ruff extension.

**Check.** Saving a deliberately messy file reformats it identically on two machines.

**Cost and limits.** VS Code is free to use; some extensions and AI assistants are paid.

### Free tier

#### gh

*Lite · Scoop*

**Case.** Priya must open the studio's course repository and raise an issue about a broken worksheet.

PowerShell, not run:

```powershell
gh auth login
gh repo clone <org>/<course-repo>
gh issue create --title "Worksheet 3 link broken" --body "Steps to reproduce: open week-3.md"
```

**Check.** gh issue list shows the new issue with its number.

**Cost and limits.** The CLI is free. GitHub itself has a free plan with limits and paid plans above it.

## Pitfalls

- Open a new PowerShell window after a Scoop install so PATH refreshes
- Windows PowerShell 5.1 writes UTF-16 with the > operator; use Set-Content -Encoding utf8 for files other tools will read
- Never commit a .env file

## Checkpoint

1. Why pin versions?
2. When is DuckDB better than SQLite?
3. What proves a commit is published?

<details><summary>Answers</summary>

1. So a colleague can rebuild the same result next month.
2. For analytical scans and joins over files; SQLite suits small transactional application data.
3. The remote shows the same commit hash as your local log.

</details>
