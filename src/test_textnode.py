import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_default_none_url_matches_explicit_none(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, None)
        self.assertEqual(node, node2)

    def test_eq_with_matching_urls(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        node2 = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        self.assertEqual(node, node2)

    def test_not_eq_none_url_vs_url(self):
        node = TextNode("Boot.dev", TextType.LINK, None)
        node2 = TextNode("Boot.dev", TextType.LINK, "https://www.boot.dev")
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node2, node)

    def test_not_eq_none_url_vs_empty_string(self):
        node = TextNode("Boot.dev", TextType.LINK, None)
        node2 = TextNode("Boot.dev", TextType.LINK, "")
        self.assertNotEqual(node, node2)

    def test_not_eq_different_text(self):
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("Different text", TextType.BOLD, None)
        self.assertNotEqual(node, node2)

    def test_not_eq_different_text_type(self):
        node = TextNode("This is a text node", TextType.BOLD, None)
        node2 = TextNode("This is a text node", TextType.ITALIC, None)
        self.assertNotEqual(node, node2)

    def test_not_eq_different_url(self):
        node = TextNode("Boot.dev", TextType.LINK, "https://a.example.com")
        node2 = TextNode("Boot.dev", TextType.LINK, "https://b.example.com")
        self.assertNotEqual(node, node2)

    def test_not_eq_non_textnode_types(self):
        node = TextNode("This is a text node", TextType.BOLD)
        for other in (None, "This is a text node", 42, ("This is a text node", TextType.BOLD)):
            with self.subTest(other=other):
                self.assertFalse(node == other)
                self.assertTrue(node != other)

    def test_eq_runtime_none_fields(self):
        # Covers callers that bypass type hints at runtime
        node_none_text = TextNode(None, TextType.BOLD)  # type: ignore[arg-type]
        self.assertNotEqual(node_none_text, TextNode("None", TextType.BOLD))

        node_none_type = TextNode("text", None)  # type: ignore[arg-type]
        self.assertNotEqual(node_none_type, TextNode("text", TextType.BOLD))

    def test_repr_with_none_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(repr(node), "TextNode(This is a text node, bold, None)")

if __name__ == "__main__":
    unittest.main()
