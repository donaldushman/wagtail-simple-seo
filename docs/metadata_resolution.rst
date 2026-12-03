
Metadata resolution
===================

wagtail-simple-seo resolves metadata using configurable
page-level sources, Wagtail's built-in page fields,
and site-wide defaults.

Source lists
------------

Each metadata source list contains attribute names
that are evaluated in order.

The first populated value is used. Missing attributes
and empty values are skipped.

Image sources are additionally checked to ensure that
they contain valid Wagtail image objects.

SEO title
---------

The default source list is:

.. code-block:: python

   seo_pagetitle_sources = ["seo_title"]

Resolution order:

#. First populated configured source.
#. Page title combined with the Wagtail site name.
#. Page title alone if no site name is available.

An explicitly configured SEO title is used as-is.
The site name is not automatically appended to it.

Meta description
----------------

The default source list is:

.. code-block:: python

   seo_description_sources = ["search_description"]

Resolution order:

#. First populated configured source.
#. Site-wide default description.
#. Empty value.

When no description is available, the corresponding
metadata tags are omitted.

Canonical URL
-------------

The default source list is:

.. code-block:: python

   canonical_url_sources = ["canonical_url"]

Resolution order:

#. First populated configured source.
#. The page's full URL, provided by Wagtail.
#. Empty value if no URL is available.

An explicitly configured canonical URL is used as-is.

Social image
------------

The default source list is:

.. code-block:: python

   seo_image_sources = ["og_image"]

Resolution order:

#. First valid Wagtail image from the configured sources.
#. Site-wide default social image.
#. No image.

The selected image is used to generate an original-size
Wagtail rendition.

Absolute image URLs are preserved. Relative image URLs
are converted to absolute URLs using the associated
Wagtail site's root URL, when available.

If no site is available, a relative image URL is returned
unchanged.

Site name
---------

The site name is obtained from the Wagtail site
associated with the page.

It is used in the default SEO title and the
``og:site_name`` metadata tag.

If no site name is available, the site-name tag is
omitted.

Search engine indexing
----------------------

The ``noindex`` field controls whether the following
robots directive is generated:

.. code-block:: html

   <meta name="robots" content="noindex, follow">

The default behavior is to omit the robots directive.

Utility functions
-----------------

The metadata resolution functions are available in
``wagtail_simple_seo.utils`` and can also be used
directly by application code.

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Function
     - Returns
   * - ``get_seo_title(page)``
     - Resolved SEO title.
   * - ``get_seo_description(page)``
     - Resolved meta description.
   * - ``get_canonical_url(page)``
     - Resolved canonical URL.
   * - ``get_seo_image(page)``
     - Wagtail image object or None.
   * - ``get_seo_image_url(page)``
     - Resolved social image URL.
   * - ``get_seo_site(page)``
     - Associated Wagtail site or None.
   * - ``get_seo_site_name(page)``
     - Associated Wagtail site name.

These functions use the same resolution behavior as
the metadata template tag.
