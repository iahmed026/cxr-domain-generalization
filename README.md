# Cross-dataset generalization for pneumonia detection in chest X-rays

Two-person research project. No measured results yet. Research use only.

## First run in VS Code
Open the repository folder. In the terminal, use Python 3.11 for the local checks.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m unittest discover -s tests -v
```

These tests use synthetic identifiers only. No GPU or packages required.
Keep private inputs outside Git. To check a local CSV with columns site,patient_id,split,label run
`python scripts/audit.py data/manifest.csv`. Use stable globally linked pseudonyms.
This check cannot establish independence if identifiers differ between sources.

## Cloud GPU check
Select a GPU runtime in Colab. Run these lines in a notebook cell after cloning.
Use the PR branch until merged, then replace setup/day-one with main.

```python
!git clone -b setup/day-one https://github.com/iahmed026/cxr-domain-generalization.git
%cd cxr-domain-generalization
%pip install -r requirements.txt
!python scripts/smoke.py
```

This performs a synthetic training step without downloading weights. Check that the device
reads cuda. Record the runtime versions. Never paste tokens or patient records into notebooks.

## Collaboration after merge
Both members clone the repository and open the folder in VS Code.
Run git switch main and git pull --ff-only before branching.
Member 1 runs git switch -c feature/data-pipeline.
Member 2 runs git switch -c feature/model-training.
Push your branch with git push -u origin HEAD and request review from the other member.
Review staged files before committing. Only publish approved aggregate results.

See [roadmap](ROADMAP.md), [protocol](RESEARCH.md) and [handoff](PROJECT_STATUS.md).
