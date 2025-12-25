# src/nodes/blog_node.py

import re
from src.states.blogstate import BlogState


class BlogNode:
    def __init__(self, llm):
        self.llm = llm

    def _clean_title(self, raw: str) -> str:
        s = (raw or "").strip()
        s = re.sub(r"^\s*#{1,6}\s*", "", s)

        for line in s.splitlines():
            line = line.strip()
            if line:
                s = line
                break

        s = s.strip().strip('"').strip("'").strip()
        s = s.replace("**", "").replace("*", "").strip()
        return s[:120]

    def title_creation(self, state: BlogState):
        topic = (state.get("topic") or "").strip()
        if not topic:
            return state

        prompt = f"""
You are an SEO blog title generator.
Output ONLY one clean title (no markdown, no quotes).
Max 80 characters.

Topic: {topic}
""".strip()

        response = self.llm.invoke(prompt)
        title = self._clean_title(getattr(response, "content", str(response)))

        blog = dict(state.get("blog") or {})
        blog["title"] = title
        return {**state, "blog": blog}

    def content_generation(self, state: BlogState):
        topic = (state.get("topic") or "").strip()
        if not topic:
            return state

        blog = dict(state.get("blog") or {})
        title = blog.get("title", "Agentic AI")

        prompt = f"""
Write a detailed Markdown blog on: {topic}

Start with H1 exactly:
{title}

Include:
- Intro
- What makes Agentic AI different from chatbots?
- Core building blocks
- 2 real-world use cases
- Challenges & risks
- Conclusion
""".strip()

        response = self.llm.invoke(prompt)
        blog["content"] = getattr(response, "content", str(response))

        return {**state, "blog": blog}

    def route(self, state: BlogState):
        # normalize language
        lang = (state.get("current_language") or "english").strip().lower()

        if lang == "hi":
            lang = "hindi"
        elif lang == "fr":
            lang = "french"
        elif lang == "es":
            lang = "spanish"
        elif lang in {"te", "tel"}:
            lang = "telugu"

        if lang not in {"english", "hindi", "french", "spanish", "telugu"}:
            lang = "english"

        # decide next step
        if lang == "hindi":
            next_step = "hindi_translation"
        elif lang == "french":
            next_step = "french_translation"
        elif lang == "spanish":
            next_step = "spanish_translation"
        elif lang == "telugu":
            next_step = "telugu_translation"
        else:
            next_step = "end"

        return {**state, "current_language": lang, "next": next_step}

    def translation(self, state: BlogState):
        blog = dict(state.get("blog") or {})
        content = blog.get("content", "")
        lang = state.get("current_language", "english")

        if not content.strip():
            return state

        prompt = f"""
Translate the following content into {lang}.
Preserve Markdown formatting.

CONTENT:
{content}
""".strip()

        response = self.llm.invoke(prompt)
        blog["content"] = getattr(response, "content", str(response))
        return {**state, "blog": blog}
