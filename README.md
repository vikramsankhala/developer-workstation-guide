# Personal Developer Workstation Guide

Case-based tutorials for a personal developer workstation, with the code beside them. By Vikram Singh Sankhala, Solinexta AI.

[Read the guide](https://claude.ai/artifact/EXeDpPmHgADpHa4dvyQwfD)

## What is here

| Folder or file | Contents |
|---|---|
| [`labs/`](labs/) | 23 laboratories: case, worked lab, costs, 434 software tutorials, pitfalls, checkpoint |
| [`capstones/`](capstones/) | 10 cross-laboratory projects, from framing to post-deployment operation |
| [`catalogue.csv`](catalogue.csv) | Every software entry with cost group, install route and test status |
| [`COSTS.md`](COSTS.md) | Free, free-tier and paid, listed separately, with sources for checked prices |
| [`docs/index.html`](docs/index.html) | The whole guide as one page, ready for GitHub Pages |
| [`scripts/run_examples.py`](scripts/run_examples.py) | Runs the Python examples and reports failures |

## Quick start (Windows PowerShell)

You need Git and uv. The same install and test steps run on a GitHub Windows runner; they have not been tried on a desktop Windows machine.

```powershell
git clone https://github.com/vikramsankhala/developer-workstation-guide.git
Set-Location developer-workstation-guide
uv venv .venv --python 3.12
uv pip install --python .venv --link-mode=copy -r requirements.txt
.venv\Scripts\python.exe scripts\run_examples.py labs/03
```

Some examples also need FFmpeg, Tesseract or the Cairo library installed on the system. On Windows, the Tesseract installer folder (`C:\Program Files\Tesseract-OCR`) also supplies the Cairo library once it is on your `PATH`.

## Test status

| Item | Status |
|---|---|
| Python worked labs (22) | Ran on Linux and Windows, Python 3.12 |
| Python software tutorials (138) | Ran on Linux and Windows, Python 3.12 |
| Capstone code cores (10) | Ran on Linux and Windows with synthetic data |
| Automated run on every push | 170 passed, 0 failed on GitHub's Ubuntu and Windows runners, 3 December 2026 |
| PowerShell, desktop, server, web and hardware steps | Not run |
| Capstone deployment and operation steps | Not rehearsed |

## Cost groups

| Group | Entries |
|---|---|
| Free | 397 |
| Free tier or free with conditions | 34 |
| Paid | 3 |

Paid upgrades and alternatives are listed inside each laboratory.

## Two version notes

- `mcp` 2.x renamed `FastMCP` to `MCPServer`.
- The tested DoWhy version needs `networkx<3.5`, so it has its own requirements file.

## Laboratories

| No. | Laboratory | Entries |
|---|---|---|
| 01 | [Core developer utilities](labs/01-core-developer-utilities/) | 17 |
| 02 | [AI and agentic frameworks](labs/02-ai-and-agentic-frameworks/) | 26 |
| 03 | [Mathematics and scientific computing](labs/03-mathematics-and-scientific-computing/) | 14 |
| 04 | [Quantum computing](labs/04-quantum-computing/) | 6 |
| 05 | [Financial engineering](labs/05-financial-engineering/) | 13 |
| 06 | [Audio and sound engineering](labs/06-audio-and-sound-engineering/) | 12 |
| 07 | [Video production and editing](labs/07-video-production-and-editing/) | 16 |
| 08 | [Graphics and digital design](labs/08-graphics-and-digital-design/) | 10 |
| 09 | [Scientific and mathematical animation](labs/09-scientific-and-mathematical-animation/) | 11 |
| 10 | [Publishing and educational content](labs/10-publishing-and-educational-content/) | 18 |
| 11 | [Automated multimedia production](labs/11-automated-multimedia-production/) | 13 |
| 12 | [Education and learning management](labs/12-education-and-learning-management/) | 18 |
| 13 | [Professional training and instructional design](labs/13-professional-training-and-instructional-design/) | 19 |
| 14 | [Academic research and literature review](labs/14-academic-research-and-literature-review/) | 33 |
| 15 | [Statistical research and econometrics](labs/15-statistical-research-and-econometrics/) | 23 |
| 16 | [Causal inference and experimental research](labs/16-causal-inference-and-experimental-research/) | 17 |
| 17 | [Scientific and engineering simulation](labs/17-scientific-and-engineering-simulation/) | 23 |
| 18 | [Electronics and semiconductor R&D](labs/18-electronics-and-semiconductor-r-d/) | 27 |
| 19 | [Advanced mathematics and formal verification](labs/19-advanced-mathematics-and-formal-verification/) | 20 |
| 20 | [Bioinformatics and healthcare research](labs/20-bioinformatics-and-healthcare-research/) | 28 |
| 21 | [Research reproducibility and data management](labs/21-research-reproducibility-and-data-management/) | 21 |
| 22 | [Innovation and product prototyping](labs/22-innovation-and-product-prototyping/) | 25 |
| 23 | [AI-powered education and research](labs/23-ai-powered-education-and-research/) | 24 |

## Capstones

| No. | Project | Effort estimate |
|---|---|---|
| C1 | [Evidence-grounded admissions and tutoring assistant](capstones/C01-evidence-grounded-admissions-and-tutoring-assistant/) | 4 weeks, two people |
| C2 | [Research-to-publication pipeline for a systematic review](capstones/C02-research-to-publication-pipeline-for-a-systematic-review/) | 6 weeks, scholar plus second reviewer |
| C3 | [Lecture factory: from one recording to a captioned course](capstones/C03-lecture-factory-from-one-recording-to-a-captioned-course/) | 5 weeks, trainer plus editor |
| C4 | [Treasury reserve and risk dashboard](capstones/C04-treasury-reserve-and-risk-dashboard/) | 4 weeks, analyst plus society treasurer |
| C5 | [Smart classroom occupancy and comfort monitor](capstones/C05-smart-classroom-occupancy-and-comfort-monitor/) | 6 weeks, two people |
| C6 | [Did the training work? A causal evaluation](capstones/C06-did-the-training-work-a-causal-evaluation/) | 10 weeks including follow-up |
| C7 | [ECG rhythm screening research bench](capstones/C07-ecg-rhythm-screening-research-bench/) | 8 weeks, student plus clinical mentor |
| C8 | [Quantum versus classical optimisation, honestly compared](capstones/C08-quantum-versus-classical-optimisation-honestly-compared/) | 6 weeks, faculty plus two students |
| C9 | [Verified timetabling service](capstones/C09-verified-timetabling-service/) | 6 weeks, developer plus timetable coordinator |
| C10 | [Battery digital twin for a solar learning kiosk](capstones/C10-battery-digital-twin-for-a-solar-learning-kiosk/) | 8 weeks, three people |

## Notes

Cases, organisations and figures are fictional unless a source is given. Health, finance and electrical examples are for learning and are not professional advice. See [LICENSE.md](LICENSE.md).
