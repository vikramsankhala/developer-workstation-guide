# Laboratory 12: Education and learning management

Choose and run learning platforms for the learners you actually have, and protect their data from the first day.

**Time:** about 5 hours  
**Environment:** Labs\Education\.venv

## The case

A night-school partner has 90 learners, weak internet and one volunteer administrator. They need courses, practice and honest progress records.

## You will be able to

- Compare platforms against stated constraints
- Build practice material with spaced repetition
- Auto-grade a notebook exercise fairly
- Protect learner records

## Worked laboratory

File: [`spaced_review.py`](spaced_review.py)

Output from the Linux test run:

```text
('right', 1, '2026-12-04')
('right', 2, '2026-12-11')
('wrong', 0, '2026-12-12')
('right', 1, '2026-12-15')
```

Two correct answers widen the gap, the wrong answer resets the card to a one-day gap, and the next success widens it again.

**Prompt for an AI coding assistant**

```text
Turn spaced_review.py into a small module with tests. Add a daily cap of 20 cards and show which cards are deferred. Explain how this differs from Anki's own scheduler.
```

**Verify:** A card answered wrong must always come back the next day.

## Costs

### Free

- Anki desktop, Xournal++, JupyterLab, ipywidgets, nbgrader, Moodle, Open edX, H5P core, Kolibri, eXeLearning, PhET, Scratch, Blockly, GCompris, OpenBoard, Chamilo, JupyterHub (self-hosted software; hosting costs are yours)

### Free tier or free with conditions

- GeoGebra is free for non-commercial use
- H5P and Moodle have vendor-hosted services with trials or free levels (check vendor terms)

### Paid options

- AnkiMobile for iOS
- MoodleCloud and Moodle Partner hosting
- H5P.com
- Canvas, Blackboard and similar commercial platforms
- Servers, backups and support for self-hosting

## Software tutorials

### Free

#### anki

*Lite · Scoop*

**Case.** Learners forget electrical symbols between weekend classes.

Steps, not run:

1. Create a deck with image-front cards and one fact per card.
2. Set a daily new-card limit.
3. Export an .apkg and share it with a note on how to import.

**Check.** A learner imports it on a second machine with images intact.

**Cost and limits.** Desktop and Android apps are free; the iOS app is paid.

#### xournalplusplus

*Lite · Scoop*

**Case.** A tutor marks scanned maths homework with a pen tablet.

Steps, not run:

1. Open the PDF and annotate on a new layer.
2. Highlight the first wrong step rather than only the final answer.
3. Export annotated PDF.

**Check.** The learner can read comments on a phone.

#### jupyterlab

*Lite · Python wheel*

**Case.** Learners need a worksheet where code and explanation sit together.

Steps, not run:

1. Write cells that alternate a question, a code gap and a check cell.
2. Restart and run all before sharing.
3. Share a copy with solutions removed.

**Check.** The blank copy runs without errors up to each gap.

#### ipywidgets

*Lite · Python wheel*

**Case.** Show how interest grows as a slider moves.

File: [`tools/case_ipywidgets.py`](tools/case_ipywidgets.py)

```python
import ipywidgets as w
def amt(rate): return round(10000*(1+rate/100)**5)
s=w.IntSlider(value=8,min=1,max=15,description="Rate %")
print(type(s).__name__, s.value, amt(s.value))
```

Output from the Linux test run:

```text
IntSlider 8 14693
```

**Check.** In Jupyter, w.interact(amt, rate=s) updates the figure.

#### nbgrader

*Full · Python wheel*

**Case.** 90 notebook submissions need consistent marking.

Steps, not run:

1. Mark solution and autograded test cells in the assignment source.
2. Run generate_assignment, collect submissions, then autograde.
3. Hand-review a sample and every zero score.

**Check.** A known correct submission scores full marks.

**Cost and limits.** Run untrusted submissions only in an isolated machine or container.

#### Moodle

*Manual / server / web*

**Case.** The night school needs enrolment, quizzes and a gradebook.

Steps, not run:

1. Install a test site on a spare machine or container.
2. Create one course with two roles and a ten-question quiz with feedback.
3. Take a backup and restore it into a second course.

**Check.** The restored course contains the quiz and grades settings.

**Cost and limits.** Software is free; hosting and MoodleCloud are paid or limited.

#### Open edX

*Manual / server / web*

**Case.** A university partner expects thousands of learners.

Steps, not run:

1. Estimate server size and staff time before installing.
2. Try the recommended Tutor distribution on a test host.
3. Build one section with a video and a graded problem.

**Check.** A written go or no-go with monthly running cost.

#### Kolibri

*Manual / server / web*

**Case.** A village centre has no reliable internet.

Steps, not run:

1. Install on one PC and import a channel while online.
2. Connect phones over a local Wi-Fi router.
3. Create a class and assign a lesson.

**Check.** A phone completes the lesson with the internet disconnected.

#### eXeLearning

*Manual / server / web*

**Case.** A teacher wants a portable web lesson without coding.

Steps, not run:

1. Build an outline of three pages with an activity on each.
2. Export as SCORM and as a website.
3. Import the SCORM package into a test course.

**Check.** Completion is recorded in the course.

#### PhET

*Manual / server / web*

**Case.** No physics lab is available for circuits.

Steps, not run:

1. Open the circuit construction kit.
2. Ask learners to predict current before closing the switch.
3. Record prediction and observation in a table.

**Check.** Each learner explains one wrong prediction.

#### Scratch

*Manual / server / web*

**Case.** A first coding session for adults who fear syntax.

Steps, not run:

1. Build a quiz sprite with ask and answer blocks.
2. Add a score variable.
3. Remix a partner's project with one improvement.

**Check.** The score resets when the green flag is clicked.

#### Blockly

*Manual / server / web*

**Case.** A custom kiosk needs block coding limited to five commands.

Steps, not run:

1. Define a toolbox with only the needed blocks.
2. Generate JavaScript from the workspace.
3. Run generated code in a sandboxed interpreter.

**Check.** No block can reach files or the network.

#### GCompris

*Manual / server / web*

**Case.** Children at the centre wait while parents attend class.

Steps, not run:

1. Install and choose activities for the age group.
2. Set the language and turn off external links.
3. Review the activity list with parents.

**Check.** A child starts an activity unaided.

#### OpenBoard

*Manual / server / web*

**Case.** The classroom projector doubles as a whiteboard.

Steps, not run:

1. Calibrate the pen on the projector screen.
2. Prepare a background grid and save the document.
3. Export the session as PDF afterwards.

**Check.** Learners receive the PDF the same day.

#### Chamilo

*Manual / server / web*

**Case.** A lighter platform is wanted for a small training team.

Steps, not run:

1. Install a test instance.
2. Recreate the same course built in Moodle.
3. Score both on setup time, mobile use and backup.

**Check.** A one-page comparison with a recommendation.

#### JupyterHub

*Manual / server / web*

**Case.** 20 learners cannot install Python on borrowed laptops.

Steps, not run:

1. Deploy a small test hub on a Linux server using The Littlest JupyterHub.
2. Create user accounts and set memory limits.
3. Load test with five simultaneous notebooks.

**Check.** One user's runaway loop does not stop others.

**Cost and limits.** Software is free; the server is not.

### Free tier

#### H5P

*Manual / server / web*

**Case.** A safety video should pause and ask questions.

Steps, not run:

1. Use the H5P activity inside Moodle or Lumi.
2. Add three interactions with feedback for wrong choices.
3. Test with keyboard only.

**Check.** All questions are reachable without a mouse.

**Cost and limits.** The content types are open source; H5P.com is a paid service.

#### GeoGebra

*Manual / server / web*

**Case.** Students should drag a triangle and watch angle sums.

Steps, not run:

1. Construct a triangle with angle measurements.
2. Add a text object showing the sum.
3. Share the file and a task sheet.

**Check.** The sum stays 180 degrees as points move.

**Cost and limits.** Free for non-commercial use; commercial use needs a licence.

## Pitfalls

- A free platform still needs paid hosting and a person to patch it
- Auto-grading without human appeal is unfair
- Collect the least learner data you can

## Checkpoint

1. First question when choosing a platform?
2. Why pilot with five learners?
3. What is spaced repetition?

<details><summary>Answers</summary>

1. Who the learners are and under what constraints.
2. To find access and wording problems cheaply.
3. Reviewing at growing intervals, reset after failure.

</details>
