import runpy
from pathlib import Path

# Find the main Admin Dashboard file
dashboard_path = (
    Path(__file__).resolve().parent.parent
    / "admin_dashboard.py"
)

# Execute the main dashboard whenever this page loads
runpy.run_path(str(dashboard_path))
