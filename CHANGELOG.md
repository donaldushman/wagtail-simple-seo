
# Changelog

All notable changes to wagtail-simple-seo are documented in this file.

## [0.1.2]

First public release on PyPI.

### Added

- Expanded unit tests for metadata resolution and fallback behavior.
- Template rendering tests for optional metadata and HTML escaping.
- Database-backed integration tests using Wagtail page and site models.
- Statement and branch coverage reporting.
- Development and documentation dependency groups.
- Sphinx documentation.
- GitHub Actions workflows for documentation and PyPI publishing.

### Changed

- Improved metadata resolution for pages without an associated Wagtail site.
- Simplified metadata source lookup.
- Improved type annotations and code formatting.
- Expanded package metadata and project documentation.

### Compatibility

- Python 3.10 and later.
- Django 5.2, 6.0, and 6.1.
- Wagtail 7.2 through 8.x.

No database schema changes are required when upgrading from version 0.1.1.

## [0.1.1]

### Changed

- Expanded compatibility with Django 6.x and Wagtail 8.x.

## [0.1.0]

Initial release.

### Added

- Reusable SEO mixin for Wagtail page models.
- Configurable metadata source lists and fallback behavior.
- Canonical URL overrides.
- Open Graph and Twitter/X card metadata.
- Page-specific and site-wide social images.
- Site-wide default meta descriptions.
- Optional noindex directive.
- Reusable Wagtail Promote-tab panels.

[0.1.2]: https://github.com/donaldushman/wagtail-simple-seo/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/donaldushman/wagtail-simple-seo/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/donaldushman/wagtail-simple-seo/releases/tag/v0.1.0
