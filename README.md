# Workspace Outline

Create a short directory outline for a handoff, issue, or coding session. The CLI prints names and never reads file contents. Review the output before sharing because names can contain sensitive information.

Clone the repository and run with Python 3.10 or newer. No dependencies are required.

    python -B workspace_outline.py . --depth 2 --limit 50

Hidden dotenv files, Git metadata, local virtual environments, Node dependencies, and Python bytecode caches are skipped. Nested symbolic links and, on Python 3.12+, Windows junctions are listed without traversing their targets. The depth and entry limits control the size of the output.

Run tests with `python -B -m unittest -v`.
