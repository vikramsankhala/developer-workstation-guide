# Laboratory 20: Bioinformatics and healthcare research

Public or synthetic data, written approval for anything else, and no clinical claims. This is research and teaching, not diagnosis.

**Time:** about 7 hours  
**Environment:** Labs\Bioinformatics\.venv

## The case

A public-health student wants to count heartbeats in open ECG recordings and compare DNA sequences, without any patient's identity entering the laboratory.

## You will be able to

- Process sequences and signals reproducibly
- Validate a detector against known truth
- Handle data under consent and licence
- State clinical limits plainly

## Worked laboratory

File: [`beat_count.py`](beat_count.py)

Output from the Linux test run:

```text
beats 35 estimated bpm 71.8 (truth 72)
```

About 36 beats in 30 seconds and a rate close to 72, because the truth is known for simulated signals.

**Prompt for an AI coding assistant**

```text
Raise the noise in beat_count.py step by step and report where the detector's error exceeds 5 beats per minute. State clearly that this does not establish clinical performance.
```

**Verify:** With a simulated rate of 100 the estimate must move to about 100.

## Costs

### Free

- Biopython, NumPy, SciPy, NeuroKit2, WFDB, RDKit, Scanpy, SimpleITK, MNE, COBRApy, Bioconductor, BLAST+, SAMtools, PLINK, Hail, Seurat, Open Babel, DeepChem, AutoDock Vina, GROMACS, OpenMM, MONAI, 3D Slicer, PyRadiomics, scikit-survival, PyHealth, iglu

### Free tier or free with conditions

- Public Galaxy servers are free with storage quotas

### Paid options

- Cloud genomics compute and storage
- Commercial clinical analysis software
- Restricted datasets that charge access or require institutional agreements

## Software tutorials

### Free

#### biopython

*Lite · Python wheel*

**Case.** Translate a teaching sequence and find GC content.

File: [`tools/case_biopython.py`](tools/case_biopython.py)

```python
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction
s=Seq("ATGGCCATTGTAATGGGCCGCTGA"); print(s.translate(to_stop=True), round(gc_fraction(s),2))
```

Output from the Linux test run:

```text
MAIVMGR 0.54
```

**Check.** Protein MAIVMGR is printed.

#### numpy

*Lite · Python wheel*

**Case.** Count k-mers in a short read.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
s="ATATATGC"; k=[s[i:i+2] for i in range(len(s)-1)]
u,c=np.unique(k,return_counts=True); print(dict(zip(u.tolist(),c.tolist())))
```

Output from the Linux test run:

```text
{'AT': 3, 'GC': 1, 'TA': 2, 'TG': 1}
```

**Check.** AT appears three times.

#### scipy

*Lite · Python wheel*

**Case.** Cluster four samples by expression distance.

File: [`tools/case_scipy.py`](tools/case_scipy.py)

```python
from scipy.cluster.hierarchy import linkage, fcluster
print(fcluster(linkage([[1,1],[1.1,0.9],[5,5],[5.2,4.9]],"average"),2,criterion="maxclust"))
```

Output from the Linux test run:

```text
[1 1 2 2]
```

**Check.** Two clusters of two.

#### neurokit2

*Lite · Python wheel*

**Case.** Extract heart-rate variability from a simulated resting signal.

File: [`tools/case_neurokit2.py`](tools/case_neurokit2.py)

```python
import neurokit2 as nk
s=nk.ecg_simulate(duration=60,sampling_rate=250,heart_rate=65,random_state=1)
p,_=nk.ecg_peaks(s,sampling_rate=250)
print(nk.hrv_time(p,sampling_rate=250)[["HRV_MeanNN"]].round(0).iloc[0].to_dict())
```

Output from the Linux test run:

```text
{'HRV_MeanNN': 922.0}
```

**Check.** Mean interval near 920 ms.

#### wfdb

*Lite · Python wheel*

**Case.** Store an annotated recording in PhysioNet format.

File: [`tools/case_wfdb.py`](tools/case_wfdb.py)

```python
import wfdb, numpy as np
wfdb.wrsamp("rec", fs=250, units=["mV"], sig_name=["II"], p_signal=np.sin(np.arange(500)/10)[:,None], fmt=["16"])
r=wfdb.rdrecord("rec"); print(r.fs, r.sig_len, r.sig_name)
```

Output from the Linux test run:

```text
250 500 ['II']
```

**Check.** Header values are read back unchanged.

#### rdkit

*Full · Python wheel*

**Case.** Compute properties of aspirin for a chemistry class.

File: [`tools/case_rdkit.py`](tools/case_rdkit.py)

```python
from rdkit import Chem
from rdkit.Chem import Descriptors
m=Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
print(round(Descriptors.MolWt(m),1), Chem.MolFromSmiles("C1CC") is None)
```

Output from the Linux test run:

```text
180.2 True
```

**Check.** Weight 180.2, and an invalid string returns None.

#### scanpy

*Full · Python wheel*

**Case.** Filter low-quality cells in a toy single-cell matrix.

File: [`tools/case_scanpy.py`](tools/case_scanpy.py)

```python
import scanpy as sc, anndata as ad, numpy as np
X=np.random.default_rng(0).poisson(1.0,(50,200)).astype("float32"); X[:5]=0
a=ad.AnnData(X); sc.pp.filter_cells(a,min_genes=20); print(a.n_obs)
```

Output from the Linux test run:

```text
45
```

**Check.** The five empty cells are removed.

#### simpleitk

*Full · Python wheel*

**Case.** Smooth a synthetic scan and measure a region.

File: [`tools/case_simpleitk.py`](tools/case_simpleitk.py)

```python
import SimpleITK as sitk, numpy as np
a=np.zeros((20,20,20),np.float32); a[5:15,5:15,5:15]=100
img=sitk.GetImageFromArray(a); img.SetSpacing((1,1,2))
s=sitk.LabelShapeStatisticsImageFilter(); s.Execute(sitk.Cast(img>50,sitk.sitkUInt8)); print(s.GetPhysicalSize(1))
```

Output from the Linux test run:

```text
2000.0
```

**Check.** Volume is 2000 cubic mm, showing spacing matters.

#### mne

*Full · Python wheel*

**Case.** Find the alpha rhythm in synthetic EEG.

File: [`tools/case_mne.py`](tools/case_mne.py)

```python
import mne, numpy as np
fs=200; t=np.arange(fs*10)/fs
x=(np.sin(2*np.pi*10*t)+0.2*np.random.default_rng(0).normal(size=t.size))*1e-5
p,f=mne.time_frequency.psd_array_welch(x[None,:],fs,n_fft=400,verbose=False); print(f[p[0].argmax()])
```

Output from the Linux test run:

```text
10.0
```

**Check.** Peak at 10 Hz.

#### cobra

*Full · Python wheel*

**Case.** Which knockout stops growth in a toy metabolic model?

Steps, not run:

1. Install in its own environment; some dependencies ship as large builds.
2. Load the textbook model bundled with COBRApy.
3. Run optimize, then single_gene_deletion.

**Check.** Wild-type growth is positive and essential genes drop it to near zero.

#### Bioconductor

*Manual / server / web*

**Case.** Differential expression on a public count table.

PowerShell, not run:

```powershell
Rscript -e "install.packages('BiocManager', repos='https://cloud.r-project.org'); BiocManager::install('DESeq2')"
```

**Check.** The vignette example runs and versions are recorded.

#### BLAST+

*Manual / server / web*

**Case.** Search a sequence against a small local database.

PowerShell, not run:

```powershell
makeblastdb -in ref.fasta -dbtype nucl
blastn -query q.fasta -db ref.fasta -outfmt 6
```

**Check.** The expected reference is the top hit with high identity.

#### SAMtools

*Manual / server / web*

**Case.** Summarise alignment quality.

PowerShell, not run:

```powershell
samtools sort -o s.bam in.bam
samtools index s.bam
samtools flagstat s.bam
```

**Check.** Mapped percentage is recorded.

**Cost and limits.** Use WSL or a container.

#### PLINK

*Manual / server / web*

**Case.** Quality filters on a public genotype set.

PowerShell, not run:

```powershell
plink --bfile demo --maf 0.05 --geno 0.02 --make-bed --out demo_qc
```

**Check.** Variants removed per filter are logged.

#### Hail

*Manual / server / web*

**Case.** Scale the same filters to many samples.

Steps, not run:

1. Use a supported Linux or WSL setup with Java.
2. Import a small VCF.
3. Compute variant QC.

**Check.** Counts match PLINK on the same subset.

#### Seurat

*Manual / server / web*

**Case.** Cluster single cells in R.

Steps, not run:

1. Follow the guided tutorial on the public sample set.
2. Record filtering thresholds.
3. Annotate clusters with marker genes.

**Check.** Annotations cite the markers used.

#### Open Babel

*Manual / server / web*

**Case.** Convert molecule file formats.

PowerShell, not run:

```powershell
obabel -:"CCO" -osdf --gen3d -O ethanol.sdf
```

**Check.** The SDF opens with 3D coordinates.

#### DeepChem

*Manual / server / web*

**Case.** A baseline solubility model for teaching.

Steps, not run:

1. Load the Delaney data through MoleculeNet.
2. Train a simple model with a scaffold split.
3. Report test error.

**Check.** A scaffold split is used, not only random.

#### AutoDock Vina

*Manual / server / web*

**Case.** Dock a known ligand back into its protein.

Steps, not run:

1. Prepare receptor and ligand files.
2. Define the search box and run with a fixed seed.
3. Compare the pose with the crystal structure.

**Check.** Redocking error is reported before any new molecule.

#### GROMACS

*Manual / server / web*

**Case.** Short water-box simulation.

Steps, not run:

1. Follow a recognised beginner tutorial in WSL.
2. Energy minimise, then equilibrate.
3. Plot temperature and density.

**Check.** Both stabilise near targets.

#### OpenMM

*Manual / server / web*

**Case.** Minimise a small peptide from Python.

Steps, not run:

1. Load a PDB and a force field.
2. Run minimizeEnergy.
3. Compare energies before and after.

**Check.** Energy decreases.

#### MONAI

*Manual / server / web*

**Case.** Segment a shape in synthetic images.

Steps, not run:

1. Generate toy images and masks.
2. Train a small U-Net with a held-out set.
3. Report Dice score.

**Check.** Score is on unseen data and not presented as clinical.

#### 3D Slicer

*Manual / server / web*

**Case.** Inspect a public anonymised scan.

Steps, not run:

1. Load sample data from the built-in module.
2. Segment one structure by thresholding.
3. Export the volume statistics.

**Check.** Volume is reported with the method used.

#### PyRadiomics

*Manual / server / web*

**Case.** Extract texture features from the segmentation.

Steps, not run:

1. Install in a Python version it supports.
2. Set the extraction settings in a YAML file.
3. Extract features for image and mask.

**Check.** The settings file is kept with results.

#### scikit-survival

*Manual / server / web*

**Case.** Compare survival models on a bundled data set.

Steps, not run:

1. Load a sample data set from sksurv.datasets.
2. Fit CoxPHSurvivalAnalysis.
3. Score concordance on held-out data.

**Check.** Concordance and censoring rate are reported.

#### PyHealth

*Manual / server / web*

**Case.** Prototype a readmission pipeline on synthetic records.

Steps, not run:

1. Use synthetic or openly licensed data only.
2. Build the task and a baseline model.
3. Audit performance by subgroup.

**Check.** Subgroup gaps are stated.

#### iglu

*Manual / server / web*

**Case.** Summarise synthetic glucose traces in R.

PowerShell, not run:

```powershell
Rscript -e "install.packages('iglu', repos='https://cloud.r-project.org')"
Rscript -e "library(iglu); print(head(mean_glu(example_data_5_subject)))"
```

**Check.** One mean per subject; no treatment advice is drawn.

### Free tier

#### Galaxy

*Manual / server / web*

**Case.** A student without Linux runs a read-quality check.

Steps, not run:

1. Upload a small public FASTQ to a public Galaxy server.
2. Run FastQC and save the history.
3. Export the workflow.

**Check.** The workflow reruns on a second sample.

**Cost and limits.** Public servers have quotas and are not for sensitive data.

## Pitfalls

- De-identification is harder than deleting names
- A research model is not a medical device
- Reference genome versions must match

## Checkpoint

1. Why simulate first?
2. What is needed before real patient data?
3. Can this detector advise a patient?

<details><summary>Answers</summary>

1. Known truth lets you measure error.
2. Ethics approval, a lawful basis and secure handling.
3. No.

</details>
