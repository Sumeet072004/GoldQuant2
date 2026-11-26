"""
Dataset Registry and Read-Only Discovery.
Implements F04-Lite Spec §3 (C-02, C-04) and Addendum §1.6.
"""

from pathlib import Path
from typing import Dict, List, Optional
from goldquant.data.safe_io import verify_dataset_directory, scan_stale_staging_and_orphans


class DatasetRegistry:
    """Manages read-only admission and discovery of published datasets."""

    def __init__(self, data_root: Path):
        self.data_root = Path(data_root)
        self.staging_root = self.data_root / ".staging"
        self.published_root = self.data_root / "published"
        self.admitted_datasets: Dict[str, Path] = {}

    def scan_and_discover(self) -> Dict[str, List[str]]:
        """Scans published area, admits valid datasets, and reports orphans without deleting."""
        orphan_report = scan_stale_staging_and_orphans(self.staging_root, self.published_root)

        if self.published_root.exists():
            for item in self.published_root.iterdir():
                if item.is_dir():
                    try:
                        if verify_dataset_directory(item):
                            self.admitted_datasets[item.name] = item
                    except Exception:
                        # Unadmitted directories remain intact and reported
                        pass

        return orphan_report

    def get_dataset_path(self, dataset_id: str) -> Optional[Path]:
        return self.admitted_datasets.get(dataset_id)
