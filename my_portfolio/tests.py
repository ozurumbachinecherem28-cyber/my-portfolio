from django.contrib.staticfiles import finders
from django.test import SimpleTestCase


class PortfolioPageTests(SimpleTestCase):
    streamflix_repository = "https://github.com/ozurumbachinecherem28-cyber/Streamflix-app"
    featured_repositories = (
        streamflix_repository,
        "https://github.com/ozurumbachinecherem28-cyber/group_project-G4",
        "https://github.com/ozurumbachinecherem28-cyber/first-django-project",
    )

    def test_pages_render_one_document_with_clock_in_body(self):
        for page in ("home", "about", "contact", "skills", "blog"):
            with self.subTest(page=page):
                response = self.client.get(f"/{page}/" if page != "home" else "/")
                self.assertEqual(response.status_code, 200)

                html = response.content.lower()
                self.assertEqual(html.count(b"<!doctype html>"), 1)
                self.assertEqual(html.count(b"<body>"), 1)
                body_start = html.index(b"<body>")
                body_end = html.index(b"</body>")
                self.assertGreater(html.index(b'id="greeting"'), body_start)
                self.assertLess(html.index(b'id="greeting"'), body_end)

    def test_recent_streamflix_project_links_to_github(self):
        for path in ("/", "/blog/"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertContains(response, "Streamflix")
                self.assertContains(response, self.streamflix_repository)
                self.assertContains(response, 'rel="noopener noreferrer"')

    def test_featured_projects_link_to_github(self):
        for path in ("/", "/blog/"):
            with self.subTest(path=path):
                response = self.client.get(path)
                for repository in self.featured_repositories:
                    with self.subTest(repository=repository):
                        self.assertContains(response, repository)

    def test_profile_photo_is_available_as_a_static_asset(self):
        self.assertIsNotNone(finders.find("image/photo 1.png"))
