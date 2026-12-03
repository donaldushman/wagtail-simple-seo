from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.test import SimpleTestCase
from wagtail.images.models import AbstractImage

from wagtail_simple_seo.utils import (
    get_canonical_url,
    get_first_value,
    get_seo_description,
    get_seo_image,
    get_seo_image_url,
    get_seo_site_name,
    get_seo_title,
)


class ResolverTests(SimpleTestCase):
    def test_first_value_uses_first_populated_source(self):
        obj = SimpleNamespace(first="", second="value")
        self.assertEqual(get_first_value(obj, ["first", "second"]), "value")

    def test_title_prefers_seo_title(self):
        page = Mock()
        page.seo_pagetitle_sources = ["seo_title"]
        page.seo_title = "Custom title"
        self.assertEqual(get_seo_title(page), "Custom title")

    def test_title_falls_back_to_page_and_site_name(self):
        page = Mock()
        page.seo_pagetitle_sources = ["seo_title"]
        page.seo_title = ""
        page.title = "About"
        page.get_site.return_value = SimpleNamespace(site_name="Example")
        self.assertEqual(get_seo_title(page), "About | Example")

    def test_canonical_url_prefers_override(self):
        page = Mock()
        page.canonical_url_sources = ["canonical_url"]
        page.canonical_url = "https://example.com/preferred/"
        self.assertEqual(
            get_canonical_url(page),
            "https://example.com/preferred/",
        )

    def test_canonical_url_falls_back_to_full_url(self):
        page = Mock()
        page.canonical_url_sources = ["canonical_url"]
        page.canonical_url = ""
        page.get_full_url.return_value = "https://example.com/about/"
        self.assertEqual(
            get_canonical_url(page),
            "https://example.com/about/",
        )

    def test_site_name_uses_wagtail_site(self):
        page = Mock()
        page.get_site.return_value = SimpleNamespace(site_name="Example")
        self.assertEqual(get_seo_site_name(page), "Example")

    @patch("wagtail_simple_seo.utils.SEOSettings.for_site")
    def test_description_falls_back_to_site_default(self, for_site):
        page = Mock()
        page.seo_description_sources = ["search_description"]
        page.search_description = ""
        page.get_site.return_value = object()
        for_site.return_value = SimpleNamespace(
            default_description="Default description"
        )
        self.assertEqual(
            get_seo_description(page),
            "Default description",
        )

    def test_first_value_ignores_missing_attributes(self):
        obj = SimpleNamespace(second="value")
        self.assertEqual(
            get_first_value(obj, ["missing", "second"]),
            "value",
        )

    def test_first_value_returns_none_when_empty(self):
        obj = SimpleNamespace(first="", second=None)
        self.assertIsNone(get_first_value(obj, ["first", "second", "missing"]))

    def test_site_name_without_site(self):
        page = Mock()
        page.get_site.return_value = None
        self.assertEqual(get_seo_site_name(page), "")

    def test_title_without_site(self):
        page = SimpleNamespace(
            seo_title="",
            title="About",
            get_site=lambda: None,
        )
        self.assertEqual(get_seo_title(page), "About")

    def test_description_prefers_page_description(self):
        page = SimpleNamespace(
            search_description="Page description",
        )
        self.assertEqual(
            get_seo_description(page),
            "Page description",
        )

    def test_description_uses_custom_source(self):
        page = SimpleNamespace(
            seo_description_sources=["search_description", "intro"],
            search_description="",
            intro="Introduction",
        )
        self.assertEqual(
            get_seo_description(page),
            "Introduction",
        )

    def test_description_without_site(self):
        page = SimpleNamespace(
            search_description="",
            get_site=lambda: None,
        )
        self.assertEqual(get_seo_description(page), "")

    @patch("wagtail_simple_seo.utils.SEOSettings.for_site")
    def test_description_with_empty_site_default(self, for_site):
        page = SimpleNamespace(
            search_description="",
            get_site=lambda: object(),
        )
        for_site.return_value = SimpleNamespace(
            default_description="",
        )
        self.assertEqual(get_seo_description(page), "")

    def test_canonical_url_without_page_url(self):
        page = SimpleNamespace(
            canonical_url="",
            get_full_url=lambda: None,
        )
        self.assertEqual(get_canonical_url(page), "")

    def test_image_prefers_page_image(self):
        image = Mock(spec=AbstractImage)
        page = SimpleNamespace(og_image=image)
        self.assertIs(get_seo_image(page), image)

    def test_image_uses_custom_source(self):
        image = Mock(spec=AbstractImage)
        page = SimpleNamespace(
            seo_image_sources=["og_image", "image"],
            og_image=None,
            image=image,
        )
        self.assertIs(get_seo_image(page), image)

    def test_image_ignores_invalid_sources(self):
        image = Mock(spec=AbstractImage)
        page = SimpleNamespace(
            seo_image_sources=["missing", "og_image", "image"],
            og_image="not an image",
            image=image,
        )
        self.assertIs(get_seo_image(page), image)

    @patch("wagtail_simple_seo.utils.SEOSettings.for_site")
    def test_image_falls_back_to_site_default(self, for_site):
        image = Mock(spec=AbstractImage)
        page = SimpleNamespace(
            og_image=None,
            get_site=lambda: object(),
        )
        for_site.return_value = SimpleNamespace(
            default_social_image=image,
        )
        self.assertIs(get_seo_image(page), image)

    @patch("wagtail_simple_seo.utils.SEOSettings.for_site")
    def test_image_with_empty_site_default(self, for_site):
        page = SimpleNamespace(
            og_image=None,
            get_site=lambda: object(),
        )
        for_site.return_value = SimpleNamespace(
            default_social_image=None,
        )
        self.assertIsNone(get_seo_image(page))

    def test_image_without_site(self):
        page = SimpleNamespace(
            og_image=None,
            get_site=lambda: None,
        )
        self.assertIsNone(get_seo_image(page))

    @patch("wagtail_simple_seo.utils.get_seo_image")
    def test_image_url_without_image(self, get_image):
        get_image.return_value = None
        self.assertEqual(get_seo_image_url(object()), "")

    @patch("wagtail_simple_seo.utils.get_seo_image")
    def test_image_url_preserves_absolute_url(self, get_image):
        image = Mock()
        image.get_rendition.return_value.url = "https://cdn.example.com/social.jpg"
        get_image.return_value = image

        self.assertEqual(
            get_seo_image_url(object()),
            "https://cdn.example.com/social.jpg",
        )

    @patch("wagtail_simple_seo.utils.get_seo_image")
    def test_image_url_resolves_relative_url(self, get_image):
        image = Mock()
        image.get_rendition.return_value.url = "/media/social.jpg"
        get_image.return_value = image

        page = SimpleNamespace(
            get_site=lambda: SimpleNamespace(
                root_url="https://example.com",
            ),
        )

        self.assertEqual(
            get_seo_image_url(page),
            "https://example.com/media/social.jpg",
        )

    @patch("wagtail_simple_seo.utils.get_seo_image")
    def test_image_url_without_site(self, get_image):
        image = Mock()
        image.get_rendition.return_value.url = "/media/social.jpg"
        get_image.return_value = image

        page = SimpleNamespace(get_site=lambda: None)

        self.assertEqual(
            get_seo_image_url(page),
            "/media/social.jpg",
        )
