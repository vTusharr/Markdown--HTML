
import unittest
from inline_markdown import split_nodes_delimiter
from textnode import TextNode, TextType

def test_split_single_pair_code():
    node = TextNode("This has a `code` bit", TextType.TEXT)
    out = split_nodes_delimiter([node], "`", TextType.CODE)
    assert len(out) == 3
    assert out[0].text == "This has a "
    assert out[0].text_type == TextType.TEXT
    assert out[1].text == "code"
    assert out[1].text_type == TextType.CODE
    assert out[2].text == " bit"
    assert out[2].text_type == TextType.TEXT