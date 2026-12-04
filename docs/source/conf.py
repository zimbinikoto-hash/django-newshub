
# Configuration file for the Sphinx documentation builder.

import os
import sys
from pathlib import Path

# Add the Django project root to Python's path.
BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

# Configure Django for documentation generation.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'news_app.settings_docs')

import django
django.setup()

# Project information.
project = 'NewsHub'
copyright = '2026, Zimbini'
author = 'Zimbini'
release = '1.0'

# Sphinx extensions.
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]

# General configuration.
templates_path = ['_templates']
exclude_patterns = []
language = 'en'

# HTML output.
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
