from django.template import Context, Template
from django.test import TestCase
from wagtail.models import Page, Site

from wagtail_simple_seo.models import SEOSettings
from wagtail_simple_seo.utils import (
    get_canonical_url,
    get_seo_description,
    get_seo_title,
)


class SEOIntegrationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        root = Page.get_first_root_node()

        cls.home = root.add_child(
            instance=Page(
                title="Example Home",
                slug="example-home",
            )
        )

        cls.site = Site.objects.create(
            hostname="example.com",
            port=80,
            site_name="Example",
            root_page=cls.home,
        )

        cls.page = cls.home.add_child(
            instance=Page(
                title="About",
                slug="about",
            )
        )

    def test_site_settings_defaults(self):
        settings = SEOSettings.for_site(self.site)

        self.assertEqual(settings.default_description, "")
        self.assertIsNone(settings.default_social_image)

    def test_metadata_falls_back_to_site_defaults(self):
        settings = SEOSettings.for_site(self.site)
        settings.default_description = "Default site description"
        settings.save()

        self.assertEqual(
            get_seo_title(self.page),
            "About | Example",
        )
        self.assertEqual(
            get_seo_description(self.page),
            "Default site description",
        )
        self.assertEqual(
            get_canonical_url(self.page),
            "http://example.com/about/",
        )

    def test_page_metadata_overrides_defaults(self):
        settings = SEOSettings.for_site(self.site)
        settings.default_description = "Default site description"
        settings.save()

        self.page.seo_title = "Custom page title"
        self.page.search_description = "Custom page description"
        self.page.save()

        self.assertEqual(
            get_seo_title(self.page),
            "Custom page title",
        )
        self.assertEqual(
            get_seo_description(self.page),
            "Custom page description",
        )

    def test_render_metadata_for_wagtail_page(self):
        settings = SEOSettings.for_site(self.site)
        settings.default_description = "Default site description"
        settings.save()

        rendered = Template("{% load seo_tags %}{% seo_meta page %}").render(
            Context({"page": self.page})
        )

        self.assertIn(
            "<title>About | Example</title>",
            rendered,
        )
        self.assertIn(
            'name="description" content="Default site description"',
            rendered,
        )
        self.assertIn(
            'rel="canonical" href="http://example.com/about/"',
            rendered,
        )
        self.assertIn(
            'property="og:site_name" content="Example"',
            rendered,
        )
        self.assertNotIn('name="robots"', rendered)
