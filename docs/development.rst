
Development
===========

Local development
-----------------

Clone the repository:

.. code-block:: console

   git clone https://github.com/donaldushman/wagtail-simple-seo.git
   cd wagtail-simple-seo

Create and activate a virtual environment:

.. code-block:: console

   python -m venv venv
   source venv/bin/activate

Install the package in editable mode with its
development dependencies:

.. code-block:: console

   pip install -e ".[dev]"

Project structure
-----------------

.. code-block:: text

   wagtail-simple-seo/
   ├── docs/
   ├── tests/
   ├── wagtail_simple_seo/
   │   ├── migrations/
   │   ├── templates/
   │   ├── templatetags/
   │   ├── apps.py
   │   ├── models.py
   │   └── utils.py
   ├── CHANGELOG.md
   ├── LICENSE
   ├── README.md
   └── pyproject.toml

The package separates its model definitions,
metadata resolution functions, and template rendering.

Testing
-------

Run the test suite:

.. code-block:: console

   pytest

The test suite includes:

* Model definition tests.
* Metadata resolution and fallback tests.
* Template rendering and HTML escaping tests.
* Database-backed integration tests using Wagtail
  page and site models.

The test configuration uses an in-memory SQLite
database. No external database service is required.

Coverage
--------

Run the test suite with coverage reporting:

.. code-block:: console

   coverage erase
   coverage run -m pytest
   coverage report -m

Coverage configuration is maintained in
``pyproject.toml``.

Both statement and branch coverage are measured.
Generated database migrations are excluded from
coverage calculations.

Code quality
------------

Ruff is used for linting and formatting.

Check the source code:

.. code-block:: console

   ruff check .
   ruff format --check .

Apply automatic fixes and formatting:

.. code-block:: console

   ruff check . --fix
   ruff format .

Django checks
-------------

Run Django's system checks using the test settings:

.. code-block:: console

   python -m django check --settings=tests.settings

Check for unintended database migration changes:

.. code-block:: console

   python -m django makemigrations --check --dry-run --settings=tests.settings

Documentation
-------------

Install the documentation dependencies:

.. code-block:: console

   pip install -e ".[docs]"

Build the documentation:

.. code-block:: console

   sphinx-build -b html -W --keep-going docs docs/_build/html

Preview the generated documentation locally:

.. code-block:: console

   python -m http.server 8000 --directory docs/_build/html

Open ``http://localhost:8000`` in a web browser.

Building distributions
----------------------

Build the source distribution and wheel:

.. code-block:: console

   python -m build

Validate the generated distributions:

.. code-block:: console

   python -m twine check --strict dist/*

Contributing
------------

Bug reports, suggestions, and pull requests are welcome.

When reporting an issue, include the relevant Python,
Django, and Wagtail versions, along with enough
information to reproduce the problem.

Changes should include appropriate tests and
documentation updates.

Visit the `GitHub repository
<https://github.com/donaldushman/wagtail-simple-seo>`_
for source code and issue tracking.
