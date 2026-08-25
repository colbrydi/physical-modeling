# Physical Modeling Unit

This repository supports the physical-modeling portion of CMSE 802. The focus is on how physical systems are represented in software, how computational rules generate behavior, and how those simulations are interpreted as scientific experiments.

This unit is designed to help students move beyond equations alone and think about how a physical process becomes a computational model. Rather than asking only what a formula predicts, we ask how a system behaves when we encode rules, parameters, and assumptions in software.

## Unit Goals

Students in this section will:

- represent physical systems as computational experiments,
- run and modify simple simulations,
- observe how model assumptions shape behavior,
- compare simulations with analytical reasoning,
- discuss the limits of approximation and validation.

The emphasis is on interpretation and experimentation, not on advanced numerical analysis for its own sake.

## Four-Class Arc

This repository is organized around a four-meeting progression:

1. Simulations as computational experiments
2. Agent-based models and emergence
3. Numerical approximation and grid-based dynamics
4. Interpretation, validation, and model criticism

A recurring workflow is:

> Real system → assumptions → computational rules → simulation → observation → interpretation → validation

## Why This Unit Matters

Many scientific problems are too complex for direct analytic solutions. In those cases, researchers use computational models to explore system behavior, test assumptions, and compare competing explanations. This unit introduces that mindset in a practical, hands-on way.

This repository is intentionally designed to support the next stage of the course workflow: after students have explored local notebooks and basic scripts, they will turn a working model into a reusable project with tests, environment documentation, and an HPC execution workflow.

The goals are not only to run code, but to ask:

- What system is being represented?
- What assumptions are built into the model?
- What behavior is real, and what is an artifact of the modeling choices?
- How do we decide whether a simulation is useful, trustworthy, or incomplete?

## Course Workflow

The repository is intentionally lightweight and class-oriented. Students should expect to:

- install and run simple simulation software,
- modify parameters and rules,
- observe changes in system behavior,
- turn the notebook prototype into a reusable script,
- add tests for obvious model and data contracts,
- lint and document the project before running it on the HPCC,
- reflect on what assumptions are driving the results,
- discuss how the model connects to the underlying physical system.

A typical progression for this unit is:

1. Prototype in a notebook.
2. Refactor the core model into a reusable script.
3. Add unit tests for basic correctness and stability checks.
4. Write a minimal project README and environment description.
5. Run the script on a development node.
6. Submit a simple batch job to the cluster.
7. Compare the local and remote execution workflows.

## Getting Started

Start here with this README. It is the landing page for the unit and points directly to the first notebook sequence.

The intended flow is:

1. [01_SIR_Intro.ipynb](01_SIR_Intro.ipynb) — simple state-based dynamics with the SIR model
2. [02-Wave_Equaiton.ipynb](02-Wave_Equaiton.ipynb) — spatial-temporal dynamics and a finite-difference wave model
3. [03-Finite_Element_Analysis.ipynb](03-Finite_Element_Analysis.ipynb) — finite-element tools, model choice, and software workflow

This repository is meant to support teaching and learning in class, not to serve as a generic software template.

## Minimal Repository Structure

This repository keeps a simple structure for classroom use:

- [README.md](README.md) — overview and orientation; this is the entry point for the unit
- [01_SIR_Intro.ipynb](01_SIR_Intro.ipynb) — first modeling exercise using a simple SIR dynamics example
- [02-Wave_Equaiton.ipynb](02-Wave_Equaiton.ipynb) — introductory spatial-temporal wave model
- [03-Finite_Element_Analysis.ipynb](03-Finite_Element_Analysis.ipynb) — finite-element tools, model choice, and software workflow
- [wave2d.py](wave2d.py) — reusable 2D wave model starter code
- [run_wave2d.py](run_wave2d.py) — example script entry point for local and cluster runs
- [tests/test_wave2d.py](tests/test_wave2d.py) — starter checks for numerical and structural correctness
- [environment.yml](environment.yml) — shared environment for the unit
- [AI_GUIDELINES.md](AI_GUIDELINES.md), [AGENTS.md](AGENTS.md), [CLAUDE.md](CLAUDE.md), and [GEMINI.md](GEMINI.md) — repo and AI guidance kept in place
- [LICENSE](LICENSE) — project license

The template-heavy scaffolding has been removed so this repo stays focused on the physical-modeling instructional flow.
