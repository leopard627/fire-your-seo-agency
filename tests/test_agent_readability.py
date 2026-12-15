"""Exercise the same stdin and exit codes the audit playbook uses."""

import subprocess
import sys
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "tools" / "agent_readability.py"


class TestReadability(unittest.TestCase):
    def audit(self, html, *args, expected=0):
        result = subprocess.run([sys.executable, str(TOOL), *args], input=html,
                                capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result.stdout

    def test_reservation_page(self):
        output = self.audit(
            '<main><h1>저녁 코스</h1><p>1인&nbsp;<strong>29,000</strong>원</p>'
            '<a href="/book?branch=1&amp;lang=ko">예약 <span>가능 시간</span></a>'
            '<a href="tel:+82212345678">전화 문의</a></main>',
            "--text", "저녁 코스", "--text", "1인 29,000원",
            "--link", "/book?branch=1&lang=ko", "--link", "tel:+82212345678")
        self.assertIn("2 distinct named links", output)

    def test_image_and_javascript_do_not_substitute_for_text_and_href(self):
        output = self.audit(
            '<h1>저녁 코스</h1><img alt="29,000원" src="price.png">'
            '<script type="application/ld+json">{"price":"29,000원"}</script>'
            '<button onclick="location.href=\'/book\'">예약</button>',
            "--text", "29,000원", "--link", "/book", expected=1)
        self.assertIn("FAIL text", output)
        self.assertIn("FAIL link", output)

    def test_hidden_content_and_placeholders(self):
        html = ('<title>Closed</title><style>/* Closed */</style><template>Closed</template>'
                '<section hidden><div>Closed</div><a href="/old">Previous</a></section>'
                '<span aria-hidden="true">Closed</span><p style="display: none">Closed</p>'
                '<input type="hidden" aria-label="Token"><input placeholder="Name"><p>Open</p>')
        output = self.audit(html, "--text", "Open", "--text", "Closed", "--link", "/old",
                            "--field", "Name", expected=1)
        self.assertIn("0/1 named fields", output)
        self.assertEqual(output.count("FAIL"), 3)

    def test_control_names(self):
        html = ('<label>Guests <select><option>4</option></select></label>'
                '<input id="date"><label for="date">Date</label>'
                '<textarea aria-labelledby="a b"></textarea><span id="a">Other</span><span id="b">notes</span>'
                '<button>Find times<span aria-hidden="true">→</span></button>'
                '<input type="submit" value="Review"><button aria-label="Next"></button>')
        output = self.audit(html, "--field", "Guests", "--field", "Date", "--field", "Other notes",
                            "--button", "Find times", "--button", "Review", "--button", "Next")
        self.assertIn("3/3 named fields, 3/3 named buttons", output)

    def test_reject_unnamed_or_placeholder_links(self):
        html = ('<p>Book</p><a href="/book"><span hidden>Book</span></a>'
                '<a href="#">Book</a><a href="javascript:void(0)">Book</a>'
                '<a href="/booking"><img alt="Times"></a><a href="/contact" aria-label="Email"></a>')
        output = self.audit(html, "--link", "/book", "--link", "#", "--link", "javascript:void(0)",
                            "--link", "/booking", "--link", "/contact", expected=1)
        self.assertEqual(output.count("FAIL link"), 3)
        self.assertIn("2 distinct named links", output)

    def test_empty_response_and_js_shell_fail(self):
        for html in ("", '<div id="app"></div><script>render("Contact")</script>'):
            with self.subTest(html=html):
                self.assertIn("empty body", self.audit(html, expected=1))

    def test_fragment_link_requires_an_exposed_destination(self):
        output = self.audit(
            '<a href="#consultation">Contact</a><a href="#gone">Gone</a><a href="#old">Old</a>'
            '<section id="consultation">Email</section><div hidden id="old">Old form</div>',
            "--link", "#consultation", "--link", "#gone", "--link", "#old", expected=1)
        self.assertEqual(output.count("FAIL link"), 2)
        self.assertIn("ok   link '#consultation'", output)

    def test_one_missing_expectation_fails_the_check(self):
        self.audit("<p>Menu</p>", "--text", "Menu", "--button", "Book", expected=1)


if __name__ == "__main__":
    unittest.main()
