
Page models
===========

The SEO mixin
-------------

The ``SeoMixin`` abstract model provides reusable SEO
fields and administrative panels for Wagtail page models.

.. code-block:: python

   from wagtail.models import Page
   from wagtail_simple_seo.models import SeoMixin


   class BasicPage(SeoMixin, Page):
       promote_panels = SeoMixin.seo_panels

The mixin adds the following fields:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Field
     - Description
   * - ``canonical_url``
     - Optional override for the page's canonical URL.
   * - ``og_image``
     - Optional social sharing image.
   * - ``noindex``
     - Requests that search engines do not index the page.

The existing Wagtail ``seo_title`` and
``search_description`` fields are reused.

After adding the mixin to a page model, create and apply
the project's database migrations:

.. code-block:: console

   python manage.py makemigrations
   python manage.py migrate

Promote panels
--------------

The mixin provides three reusable panel collections:

``seo_meta_panels``
   Metadata fields grouped under Search and Social Previews.

``seo_menu_panels``
   Navigation settings, including Show in menus.

``seo_panels``
   The combined metadata and navigation panels.

To use the complete set of panels:

.. code-block:: python

   promote_panels = SeoMixin.seo_panels

Custom Promote panels
~~~~~~~~~~~~~~~~~~~~~

Projects that customize the Promote tab can use the
individual panel groups independently.

.. code-block:: python

   from wagtail.admin.panels import FieldPanel, MultiFieldPanel

   promote_panels = [
       MultiFieldPanel(
           [
               FieldPanel("slug"),
               FieldPanel("seo_title"),
               FieldPanel("search_description"),
               FieldPanel("canonical_url"),
               FieldPanel("noindex"),
               FieldPanel("og_image"),
           ],
           heading="Search and Social Previews",
       ),
   ] + list(SeoMixin.seo_menu_panels)

Avoid including the same field in multiple panel groups.

When extending the supplied panel collections, create a
new list rather than modifying the shared class-level
lists in place.

Custom metadata sources
-----------------------

Page models can override the fields used to resolve
individual metadata values.

For example, a page model with existing ``intro`` and
``image`` fields could define:

.. code-block:: python

   class BasicPage(SeoMixin, Page):
       seo_description_sources = [
           "search_description",
           "intro",
       ]

       seo_image_sources = [
           "og_image",
           "image",
       ]

       promote_panels = SeoMixin.seo_panels

The supported source lists are:

* ``seo_pagetitle_sources``
* ``seo_description_sources``
* ``canonical_url_sources``
* ``seo_image_sources``

Sources are evaluated in the order in which they are
defined.

Image sources must resolve to valid Wagtail image objects.

See :doc:`metadata_resolution` for the complete fallback
behavior.

Pages without the mixin
-----------------------

The metadata template tag also supports standard Wagtail
pages that do not inherit ``SeoMixin``.

These pages can use Wagtail's existing SEO title and
search description fields, automatic canonical URLs,
and site-wide defaults.

The additional page-specific fields and reusable panels
require the mixin.
