# This file marks the directory as a Python package.
# We expose the main workflow here for cleaner imports in main.py.

from .orchestrator import run_workflow

__version__ = "1.0.0"
__author__ = "Rob Pressler"