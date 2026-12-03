
Installation
============

Requirements
------------

wagtail-simple-seo supports:

* Python 3.10 and later
* Django 5.2, 6.0, and 6.1
* Wagtail 7.2 through 8.x

Django 6.x requires Python 3.12 or later.
For Django 6.1, use Wagtail 8.0 or later.

The selected Python, Django, and Wagtail versions must also
be compatible with one another.

Install the package
-------------------

Install wagtail-simple-seo using pip:

.. code-block:: console

   pip install wagtail-simple-seo

Register the application
------------------------

Add ``wagtail_simple_seo`` to ``INSTALLED_APPS`` in your
Django settings:

.. code-block:: python

   INSTALLED_APPS = [
       # ...
       "wagtail_simple_seo",
   ]

Apply migrations
----------------

Run the package's database migrations:

.. code-block:: console

   python manage.py migrate

This creates the database table used to store site-wide
SEO defaults.

Next steps
----------

After installation:

#. Configure site-wide defaults as described in :doc:`configuration`.
#. Add SEO support to your page models as described in :doc:`page_models`.
#. Update your base template as described in :doc:`templates`.

Existing Wagtail sites with another SEO implementation
should also review :doc:`migration`.
