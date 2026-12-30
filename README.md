# ResearchForge Academic

Open-source, integrity-first research planning workspace for OND, HND, diploma, BSc, MSc and PhD projects across disciplines.

## First build
- Local-only web app; Python 3 standard library, no paid API required.
- Intake asks for student name, topic, award level, department, discipline, institution, minimum pages, sample size, data-collection type, referencing style, handbook rules and supervisor instructions.
- Generates level-aware starter structures, a chapter-alignment checklist and quality flags.
- Includes a review-role registry: 20 lecturer roles, 1 HOD, 15 supervisor roles, 12 dean roles, 10 independent review roles and 1 master coordinator. These are role definitions/checklists, not 59 live autonomous models.
- Exports a Markdown research blueprint.

## Integrity boundary
This software does not bypass Turnitin, iThenticate, GPTZero or other checkers; disguise AI text; spin copied passages; fabricate sources, data, results or approvals; or guarantee an academic pass. It supports original work through source traceability, critical analysis, accurate citations, documented methods and transparent AI-use records. Similarity and AI-detection scores are not conclusive proof of authorship. Follow the institution's policy.

## Run on Windows
Install Python 3.10+ from python.org and enable Add Python to PATH. Extract the repository ZIP, double-click run_windows.bat, then open http://127.0.0.1:8765. Or run python app.py in PowerShell.

## Run on macOS / Linux
Run python3 app.py and open http://127.0.0.1:8765.

## Research workflow
1. Read the department handbook and enter its exact requirements.
2. Agree topic, aim, objectives and research questions with your supervisor.
3. Build a source ledger from real scholarly sources; verify metadata, DOI and URL.
4. Critically compare theories, methods, evidence, disagreements and limitations.
5. Justify the research design, sample, instruments, ethics and analysis plan.
6. Collect and analyse real data only; never invent findings or references.
7. Check that findings answer the questions and conclusions follow from evidence.
8. Keep drafts, notes, research decisions and any required AI-use declaration.

## Scope
The first release is an offline planning and editorial-check MVP. It does not perform live database searches, write thesis chapters, execute statistics or run real autonomous LLM agents. Structures differ by discipline and institution; local handbooks and supervisor instructions override defaults.

## Guidance consulted
- University of Edinburgh dissertation guidance: https://academic-skills.ed.ac.uk/study-hub/dissertations
- University of York dissertation structure: https://subjectguides.york.ac.uk/dissertation/structure
- Leeds Beckett dissertation proposal guidance: https://libguides.leedsbeckett.ac.uk/skills-for-learning/dissertations-and-literature-reviews
- National Open University of Nigeria Research Project Manual: https://nou.edu.ng/coursewarecontent/Research%20Project%20Manual%20and%20Format.pdf
- Federal University Oye-Ekiti Responsible AI Policy: https://fuoye.edu.ng/responsible-ai-policy/
- University of British Columbia guidance on generative AI: https://www.grad.ubc.ca/current-students/student-responsibilities/use-generative-ai

## Roadmap
See docs/ROADMAP.md. Contributions welcome; detector evasion, plagiarism masking and fabrication features are out of scope.

MIT License. See LICENSE.
