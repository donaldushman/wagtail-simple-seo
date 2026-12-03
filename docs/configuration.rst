
Configuration
=============

wagtail-simple-seo requires no additional Django settings
beyond registering the application in ``INSTALLED_APPS``.

Site-wide defaults
------------------

In the Wagtail administration interface, navigate to
**Settings > SEO**.

The following settings are available:

Default meta description
   A fallback description used when none of a page's
   configured description sources provides a value.

Default social image
   A fallback image used when none of a page's configured
   image sources provides a valid Wagtail image.

Both settings are optional.

Page-specific metadata takes precedence over site-wide
defaults.

Multiple sites
--------------

SEO settings are associated with individual Wagtail sites.

In a multi-site installation, each site can maintain its
own default description and social image.

Metadata resolution uses the site associated with the
current page.

Programmatic access
-------------------

Site-wide defaults are stored in the ``SEOSettings`` model.

They can be accessed programmatically using a Wagtail
``Site`` instance:

.. code-block:: python

   from wagtail_simple_seo.models import SEOSettings

   seo_settings = SEOSettings.for_site(site)

   description = seo_settings.default_description
   image = seo_settings.default_social_image

See :doc:`metadata_resolution` for details about how these
settings participate in metadata fallback behavior.
