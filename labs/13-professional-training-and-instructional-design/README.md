# Laboratory 13: Professional training and instructional design

Design backwards from the job task: what must the person do, how will you see it, and what record is kept.

**Time:** about 5 hours  
**Environment:** Labs\Training\.venv

## The case

A manufacturer asks for a two-hour safety refresher that proves competence, not attendance, and reports completion to its own system.

## You will be able to

- Write measurable outcomes and matching assessments
- Build branching scenarios
- Package content so another system can track it
- Analyse item difficulty

## Worked laboratory

File: [`item_analysis.py`](item_analysis.py)

Output from the Linux test run:

```text
item 1 difficulty 1.00 discrimination +0.00
item 2 difficulty 0.67 discrimination +0.67
item 3 difficulty 0.67 discrimination +0.67
item 4 difficulty 0.17 discrimination +0.33
```

Item 1 is answered correctly by everyone and separates nobody. Item 4 is hard and worth reading again.

**Prompt for an AI coding assistant**

```text
Add a flag to item_analysis.py for items with discrimination below 0.2 and draft a rewrite for each, keeping the same learning outcome. Do not delete any item automatically.
```

**Verify:** Item 1 must be flagged.

## Costs

### Free

- Jinja2, Markdown, nbgrader, MkDocs, Lumi, Adapt, Twine, Ren'Py, GDevelop, Godot, Reveal.js, Slidev, Marp, PrairieLearn, STACK, Numbas, TAO community, Learning Locker open source

### Free tier or free with conditions

- SCORM Cloud trial: 3 courses or 5 GB with 10 resettable registrations
- GDevelop offers paid subscriptions above its free tool (check vendor terms)

### Paid options

- SCORM Cloud paid plans from about USD 40 a month
- Articulate and Adobe Captivate
- Hosted TAO and Learning Locker enterprise services

## Software tutorials

### Free

#### jinja2

*Lite · Python wheel*

**Case.** One course outline template must serve six clients without leaking names between them.

File: [`tools/case_jinja2.py`](tools/case_jinja2.py)

```python
from jinja2 import Template
t=Template("{{client}} refresher: {% for o in outcomes %}[{{loop.index}}] {{o}} {% endfor %}")
print(t.render(client="Plant A", outcomes=["Isolate power","Tag the switch"]))
```

Output from the Linux test run:

```text
Plant A refresher: [1] Isolate power [2] Tag the switch
```

**Check.** Only the named client's data appears.

#### markdown

*Lite · Python wheel*

**Case.** Trainers write notes in Markdown; the portal needs HTML.

File: [`tools/case_markdown.py`](tools/case_markdown.py)

```python
import markdown
print(markdown.markdown("## Lockout\n- Isolate\n- Tag", extensions=["tables"]))
```

Output from the Linux test run:

```text
<h2>Lockout</h2>
<ul>
<li>Isolate</li>
<li>Tag</li>
</ul>
```

**Check.** A heading and a two-item list are produced.

#### nbgrader

*Full · Python wheel*

**Case.** A data-skills certificate needs a graded practical.

Steps, not run:

1. Write hidden tests that check behaviour, not exact code.
2. Dry-run with a deliberately partial solution.
3. Publish the marking guide with the task.

**Check.** Partial work earns partial marks as the guide says.

#### mkdocs

*Full · Python wheel*

**Case.** Facilitator guides need versioned online pages.

PowerShell, not run:

```powershell
mkdocs new guide
Set-Location guide
mkdocs serve
```

**Check.** Editing a page refreshes the browser preview.

#### Lumi

*Manual / server / web*

**Case.** Build a branching video question offline.

Steps, not run:

1. Create an H5P branching scenario in Lumi.
2. Give each wrong path a consequence and a route back.
3. Export as SCORM.

**Check.** Every branch reaches an end screen.

#### Adapt

*Manual / server / web*

**Case.** A responsive course must work on shop-floor phones.

Steps, not run:

1. Set up the Adapt framework and create one page with blocks.
2. Add an assessment article with a pass mark.
3. Build the SCORM output.

**Check.** Layout works at 360 px width.

#### Twine

*Manual / server / web*

**Case.** Practise a difficult customer conversation.

Steps, not run:

1. Write six passages with two choices each.
2. Track a trust variable.
3. Publish to a single HTML file.

**Check.** A poor choice visibly changes a later passage.

#### RenPy

*Manual / server / web*

**Case.** A harassment-response module needs characters and dialogue.

Steps, not run:

1. Script one scene with a menu of three responses.
2. Use original or licensed art only.
3. Have a subject specialist review wording.

**Check.** Feedback explains consequences without blaming the learner.

#### Godot

*Manual / server / web*

**Case.** A 3D walkthrough of a plant floor hazard hunt.

Steps, not run:

1. Block out the room with simple meshes.
2. Add clickable hazard areas that emit signals.
3. Export for Windows and record frame rate on the target PC.

**Check.** All hazards can be found and are listed at the end.

#### Reveal.js

*Manual / server / web*

**Case.** A talk must live as a web page with code highlights.

Steps, not run:

1. Copy the starter and write sections in index.html.
2. Add speaker notes.
3. Export to PDF through the print view.

**Check.** PDF pages match slides.

#### Slidev

*Manual / server / web*

**Case.** A developer workshop deck with live code.

PowerShell, not run:

```powershell
pnpm create slidev
pnpm run dev
```

**Check.** Editing slides.md updates the browser at once.

#### Marp

*Manual / server / web*

**Case.** A trainer writes slides during a train ride, offline.

PowerShell, not run:

```powershell
"---`nmarp: true`n---`n# Lockout`n`n---`n# Tag" | Set-Content deck.md
pnpm dlx @marp-team/marp-cli deck.md --pdf
```

**Check.** A two-slide PDF is produced.

**Cost and limits.** The first dlx run downloads the tool and PDF export needs a browser.

#### PrairieLearn

*Manual / server / web*

**Case.** Randomised numeric questions reduce copying.

Steps, not run:

1. Run the course container locally.
2. Write a question with parameters generated per student.
3. Preview ten variants.

**Check.** Every variant has a correct, checkable answer.

#### STACK

*Manual / server / web*

**Case.** Algebra answers must be marked by equivalence.

Steps, not run:

1. Add the STACK question type in a test Moodle.
2. Write a response tree that accepts equivalent forms.
3. Test with a factored and an expanded answer.

**Check.** Both correct forms score full marks.

#### Numbas

*Manual / server / web*

**Case.** Quick maths drills exported to any platform.

Steps, not run:

1. Write a question with random variables in the Numbas editor.
2. Add stepped hints that cost marks.
3. Download the SCORM package.

**Check.** Hints reduce the score as stated.

### Free tier

#### GDevelop

*Manual / server / web*

**Case.** A quick sorting game for waste segregation.

Steps, not run:

1. Create sprites for items and three bins.
2. Add drag behaviour and a score event.
3. Export to web and test on a phone.

**Check.** Wrong bin gives a short reason.

**Cost and limits.** The editor is free to use; some services need a subscription.

#### TAO

*Manual / server / web*

**Case.** A certification body needs standards-based testing.

Steps, not run:

1. Review community edition requirements.
2. Author a short test using QTI items.
3. Export and reimport the package.

**Check.** Items survive the round trip.

**Cost and limits.** Community software is free; hosted editions are paid.

#### SCORM Cloud

*Manual / server / web*

**Case.** Prove the client's package tracks correctly before delivery.

Steps, not run:

1. Upload the package to a trial account with dummy learners.
2. Complete it once passing and once failing.
3. Read the registration debug log.

**Check.** Status and score match what the learner did.

**Cost and limits.** Free trial has course and registration limits; larger use is paid.

#### Learning Locker

*Manual / server / web*

**Case.** Collect xAPI statements from a simulation.

Steps, not run:

1. Stand up the open-source store on a test server.
2. Send one statement with actor, verb and object.
3. Query it back.

**Check.** The statement returns with a timestamp.

**Cost and limits.** Open-source and commercial editions differ; check current terms.

## Pitfalls

- Completion is not competence
- Branching that all ends the same teaches nothing
- Test the package in the client's system early

## Checkpoint

1. What is item discrimination?
2. Why design assessment before slides?
3. What does SCORM carry?

<details><summary>Answers</summary>

1. How much better strong learners do on the item than weak ones.
2. It keeps content tied to the job task.
3. Content packaging and tracking data to a learning system.

</details>
