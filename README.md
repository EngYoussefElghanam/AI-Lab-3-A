# Introduction to AI — Lab 3, Part A
Alexandria University • Fall 2026 • Due 17 December 2026

This is a TODO-only starter repository for two students. All Python files contain comments only; no algorithm, model, data loader, evaluation or test is implemented. Python is the chosen language (the lab also permits Java/C++).

## Team ownership

| Person | Owns | Deliverables |
|---|---|---|
| A | `src/regression/`, `src/music/softmax.py`, `tests/test_person_a.py`, `report/person_a.md` | Four regression variants, softmax, their metrics, sample inference and analysis |
| B | `src/music/data.py`, `src/music/kmeans.py`, `src/music/dbscan.py`, `src/music/run_clustering.py`, `tests/test_person_b.py`, `report/person_b.md` | Shared stratified split, scale/PCA, two cluster-based classifiers, validation tuning, metrics, inference and analysis |
| Both | `README.md`, `requirements.txt`, `report/FINAL_REPORT.md`, `results/` | Integration and final report; check all rubric items |

A: begin regression immediately. B: implement the shared music split first, then notify A. A can work on softmax independently once the contract is ready. Both use the same data loader and split (see CONTRACT.md); do not create independent music splits.

## Folder layout
- data/ — local datasets (not supplied in this starter)
- src/regression/ — house price regression, owned by A
- src/music/ — shared music data, softmax and clustering
- tests/ — TODO-only test checklists, to be implemented
- results/ — outputs produced after completing experiments
- report/ — each person's write-up and final report assembly

## Setup (after cloning)
1. Put the instructor's California housing CSV in data/california_housing.csv (local naming convention).
2. Obtain GTZAN's features_30_sec.csv and place it in data/features_30_sec.csv. No audio or images needed.
3. Agree on a Python version and dependency versions; fill requirements.txt, create a virtual environment, and install the dependencies.
4. Implement your assigned files. Treat the comments as requirements, not already working code.
5. Agree on and document how to run each experiment from the repository root. Proposed commands to enable: python -m src.regression.run, python -m src.music.softmax, python -m src.music.run_clustering.
6. Run both students' tests and experiments. Save outputs under results/ and complete the report.

## Git workflow (suggested)
- Make branches person-a/regression-softmax and person-b/music-clustering.
- B commits the shared data interface first; merge it to main and A pulls it into their branch.
- Keep A and B report sections separate while developing.
- Merge both branches, rerun all models on the agreed split, then assemble the report together.
- Do not commit raw datasets, virtual environments or temporary caches.

## Definition of done
See CHECKLIST.md. Deliver the well-commented completed code and report; the skeleton alone does not satisfy the lab.
