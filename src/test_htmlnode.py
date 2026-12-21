import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html_multiple_and_empty(self):
        node_with_props = HTMLNode(
            "a",
            "Click here",
            None,
            {"href": "https://example.com", "target": "_blank"},
        )
        self.assertEqual(
            node_with_props.props_to_html(),
            'href="https://example.com" target="_blank"',
        )

        node_without_props = HTMLNode("p", "Hello", None, None)
        self.assertEqual(node_without_props.props_to_html(), "")

    def test_init_stores_fields(self):
        child = HTMLNode("span", "inner", None, None)
        parent = HTMLNode("div", None, [child], {"class": "container"})

        self.assertEqual(parent.tag, "div")
        self.assertIsNone(parent.value)
        self.assertEqual(parent.children, [child])
        self.assertEqual(parent.props, {"class": "container"})

    def test_to_html_raises_not_implemented(self):
        node = HTMLNode("p", "Hello", None, None)
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_repr_contains_fields(self):
        node = HTMLNode("p", "Hello", None, {"class": "lead"})
        representation = repr(node)

        self.assertIn("tag=p", representation)
        self.assertIn("value=Hello", representation)
        self.assertIn("children=None", representation)


if __name__ == "__main__":
    unittest.main()
