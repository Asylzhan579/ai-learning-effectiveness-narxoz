"""Run tests, analysis, figures, tables and (if LaTeX is installed) the paper."""
import shutil
import subprocess
import sys

steps = [[sys.executable, "-m", "unittest", "discover", "-s", "tests"],
         [sys.executable, "-m", "src.make_assets"],
         [sys.executable, "-m", "src.simulate"]]
for step in steps:
    subprocess.run(step, check=True)
with open("results/run_log.txt", "w", encoding="utf-8") as log:
    subprocess.run([sys.executable, "-m", "src.process_data"], stdout=log, check=True)
if shutil.which("latexmk"):
    subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd="paper", check=True)
