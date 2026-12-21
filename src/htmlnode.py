from __future__ import annotations

class HTMLNode:

    def __init__(self, tag:str|None, value:str|None,
                children: list[HTMLNode]|None, props: dict[str, str]|None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        raise NotImplementedError

    def props_to_html(self) -> str:
        formatted_props = ""

        if (self.props):
            for key in self.props:
                if len(formatted_props) > 0:
                    formatted_props += " "

                formatted_props += f"{key}=\"{self.props[key]}\""

        return formatted_props

    def __repr__(self) -> str:
        repr = ""

        repr += f"tag={self.tag}"
        repr += f"value={self.value}"
        repr += f"children={self.children}"
        repr += f"props={self.props_to_html()}"

        return repr
