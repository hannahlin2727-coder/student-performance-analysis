"""Execute the notebook and regenerate the portable HTML report."""
from pathlib import Path
import os
import sys
from nbclient import NotebookClient
from nbconvert import HTMLExporter
import nbformat

root = Path(__file__).resolve().parent
os.environ.setdefault("MPLBACKEND", "Agg")
notebook = nbformat.read(root / "analysis.ipynb", as_version=4)
client = NotebookClient(notebook, timeout=180, resources={"metadata": {"path": str(root)}})
# Use the same Python environment as this script, regardless of saved kernel metadata.
client.create_kernel_manager()
client.km.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
client.execute()
nbformat.write(notebook, root / "analysis.ipynb")
exporter = HTMLExporter(template_name="classic")
exporter.embed_images = True
body, _ = exporter.from_notebook_node(notebook)
(root / "report.html").write_text(body, encoding="utf-8")
print("Success: analysis.ipynb, report.html, and four figures regenerated.")
