# src/graphs/graph_builder.py

from langgraph.graph import StateGraph, START, END

from src.states.blogstate import BlogState
from src.nodes.blog_node import BlogNode
from src.llms.groqllm import GroqLLM


class GraphBuilder:
    def __init__(self, llm):
        self.llm = llm

    def build_topic_graph(self):
        g = StateGraph(BlogState)
        node = BlogNode(self.llm)

        g.add_node("title_creation", node.title_creation)
        g.add_node("content_generation", node.content_generation)

        g.add_edge(START, "title_creation")
        g.add_edge("title_creation", "content_generation")
        g.add_edge("content_generation", END)

        return g.compile()

    def build_language_graph(self):
        g = StateGraph(BlogState)
        node = BlogNode(self.llm)

        # nodes
        g.add_node("title_creation", node.title_creation)
        g.add_node("content_generation", node.content_generation)
        g.add_node("route", node.route)

        # translation nodes
        g.add_node("hindi_translation", lambda s: node.translation({**s, "current_language": "hindi"}))
        g.add_node("french_translation", lambda s: node.translation({**s, "current_language": "french"}))
        g.add_node("spanish_translation", lambda s: node.translation({**s, "current_language": "spanish"}))
        g.add_node("telugu_translation", lambda s: node.translation({**s, "current_language": "telugu"}))

        # edges
        g.add_edge(START, "title_creation")
        g.add_edge("title_creation", "content_generation")
        g.add_edge("content_generation", "route")

        # conditional routing: uses state["next"]
        g.add_conditional_edges(
            "route",
            lambda s: s.get("next", "end"),
            {
                "hindi_translation": "hindi_translation",
                "french_translation": "french_translation",
                "spanish_translation": "spanish_translation",
                "telugu_translation": "telugu_translation",
                "end": END,
            },
        )

        # end edges
        g.add_edge("hindi_translation", END)
        g.add_edge("french_translation", END)
        g.add_edge("spanish_translation", END)
        g.add_edge("telugu_translation", END)

        return g.compile()

    def setup_graph(self, usecase: str):
        usecase = (usecase or "").strip().lower()
        if usecase == "language":
            return self.build_language_graph()
        return self.build_topic_graph()


# -------------------------------------------------------------------
# LangGraph Studio / langgraph_api requires a top-level export named `graph`
# -------------------------------------------------------------------
_llm = GroqLLM().get_llm()
_builder = GraphBuilder(_llm)

graph = _builder.setup_graph(usecase="language")
