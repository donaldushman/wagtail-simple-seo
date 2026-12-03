
wagtail-simple-seo
==================

Lightweight SEO metadata and social sharing support for Wagtail.

``wagtail-simple-seo`` provides a small, reusable SEO layer for
Wagtail sites that need standard page metadata, configurable
fallbacks, and simple editorial controls.

The package is designed to be easy to integrate, configure,
and maintain without introducing unnecessary complexity.

Features
--------

* SEO titles and meta descriptions
* Canonical URL overrides
* Open Graph metadata
* Twitter/X card metadata
* Page-specific and site-wide social images
* Configurable metadata sources and fallback behavior
* Optional noindex directive
* Reusable Wagtail Promote-tab panels
* Site-specific metadata defaults

Scope
-----

The package intentionally does not provide SEO scoring,
content analysis, search-result previews, or structured-data
builders.

These concerns are left to the application or to specialized
packages.

Contents
--------

.. toctree::
   :maxdepth: 2
   :caption: Getting started

   installation
   configuration
   page_models
   templates

.. toctree::
   :maxdepth: 2
   :caption: Reference

   metadata_resolution
   migration

.. toctree::
   :maxdepth: 2
   :caption: Project information

   development
   changelog

Project resources
-----------------

* `GitHub repository <https://github.com/donaldushman/wagtail-simple-seo>`_
* `PyPI <https://pypi.org/project/wagtail-simple-seo/>`_
* `Issue tracker <https://github.com/donaldushman/wagtail-simple-seo/issues>`_

License
-------

wagtail-simple-seo is released under the MIT License.
