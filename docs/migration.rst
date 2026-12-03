
Migrating an existing site
==========================

wagtail-simple-seo is designed to support incremental
migration from existing SEO implementations.

Wagtail already provides the ``seo_title`` and
``search_description`` fields. Existing page models
may also contain compatible canonical URL and social
image fields.

Depending on the existing implementation, it may be
possible to preserve these values without significant
database schema changes.

.. important::

   The exact migration process depends on the existing
   application's models, field definitions, and
   migration history.

   Always back up the database and review generated
   migrations before applying them.

Install the package
-------------------

Install wagtail-simple-seo and register it in
``INSTALLED_APPS`` alongside the existing SEO application,
if applicable.

Apply the package's initial migration:

.. code-block:: console

   python manage.py migrate wagtail_simple_seo

Keeping both applications installed temporarily allows
the migration to be completed incrementally.

Update page models
------------------

Replace the existing SEO mixin or field definitions
with ``SeoMixin``.

.. code-block:: python

   from wagtail.models import Page
   from wagtail_simple_seo.models import SeoMixin


   class BasicPage(SeoMixin, Page):
       promote_panels = SeoMixin.seo_panels

The mixin provides:

* ``canonical_url``
* ``og_image``
* ``noindex``

Create the project's database migrations:

.. code-block:: console

   python manage.py makemigrations

Review the generated operations carefully.

Compatible existing fields may be retained without
requiring database schema changes. In other cases,
field alterations or data migrations may be necessary.

Once the migrations have been reviewed, apply them:

.. code-block:: console

   python manage.py migrate

Review administrative panels
----------------------------

Existing page models may define custom Promote panels.

Review these definitions to ensure that fields are
not included more than once.

For example, adding ``search_description`` explicitly
and then including ``SeoMixin.seo_meta_panels`` would
display the field twice.

See :doc:`page_models` for examples of custom panel
configuration.

Update templates
----------------

Replace the existing metadata rendering with:

.. code-block:: django

   {% load seo_tags %}
   {% seo_meta page %}

Place the template tag inside the document's
``<head>`` element.

Remove previous metadata tags to avoid duplicate output.

Review any structured-data or schema templates
separately. wagtail-simple-seo does not provide
structured-data generation.

Review site-wide settings
-------------------------

Existing SEO applications may store information
beyond standard page metadata, including:

* Organization descriptions
* Contact information
* Addresses
* Social media accounts
* Structured-data configuration

Determine whether this information is still used
before removing the previous implementation.

Information that belongs to the website itself can
often be moved into application-specific Wagtail
site settings.

Configure the new default meta description and
social image under **Settings > SEO**.

Existing site-wide defaults are not automatically
copied from another application's settings.

Verify the migration
--------------------

Before removing the previous implementation, verify
the updated site in a development or staging environment.

Recommended checks include:

* Existing SEO titles and descriptions are preserved.
* Canonical URLs are correct.
* Existing social images remain available.
* Site-wide defaults are applied as expected.
* Promote panels contain the appropriate fields.
* Generated HTML contains no duplicate metadata.
* Search engine indexing directives are correct.
* Application-specific structured data remains available,
  where required.

Remove the previous implementation
----------------------------------

Once application code and templates no longer depend
on the previous implementation:

#. Remove the old application from ``INSTALLED_APPS``.
#. Remove its Python dependency, if applicable.
#. Run Django's system checks and application tests.

.. code-block:: console

   python manage.py check
   python manage.py makemigrations --check --dry-run
   python manage.py test

Existing migration files may still reference the previous
application. Review migration dependencies before removing
the application or its Python package.

Database cleanup can be handled separately after the
migration has been verified.

Avoid removing old database tables until you have
confirmed that their data is no longer required.
