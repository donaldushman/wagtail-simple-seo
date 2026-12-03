from importlib.metadata import version as package_version

project = "wagtail-simple-seo"
copyright = "2026, Donald Ushman"
author = "Donald Ushman"

release = package_version("wagtail-simple-seo")
version = release

extensions = [
    "myst_parser",
    "sphinx.ext.intersphinx",
]

templates_path = ["_templates"]

exclude_patterns = [
    "_build",
    "Thumbs.db",
    ".DS_Store",
]

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]

html_theme_options = {
    "navigation_depth": 3,
    "collapse_navigation": False,
    "style_external_links": True,
}

html_context = {
    "display_github": True,
    "github_user": "donaldushman",
    "github_repo": "wagtail-simple-seo",
    "github_version": "main",
    "conf_py_path": "/docs/",
}

intersphinx_mapping = {
    "python": ("https://docs.python.org/3/", None),
    "django": ("https://docs.djangoproject.com/en/stable/", None),
    "wagtail": ("https://docs.wagtail.org/en/stable/", None),
}
