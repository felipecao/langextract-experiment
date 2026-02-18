import os

import langextract as lx
from langextract.core.data import ExampleData, Extraction

from html import read_html_file


class BlogPostDataExtractor:
    def __init__(self):
        self._api_key=os.environ.get('OPENAI_API_KEY')
        self._prompt = """
        You're provided with the contents of a blog post in HTML format.
        Your task is to extract the following data points from said blog post:
        
        # data points
        - authors (string): a comma-separated list of authors. include only their names. do not include their email addresses or any other contact information.
        - title (string): the title of the blog post
        - publish_date (date): the date the blog post was published. Format: YYYY-MM-DD
        - first_paragraph (string): the first paragraph of the blog post
        - summary (string): the summary of the blog post
        """

    def extract_data(self, blog_post_html: str):
        result = lx.extract(
            text_or_documents=blog_post_html,
            prompt_description=self._prompt,
            examples=self._build_examples(),
            api_key=self._api_key,
            model_id="gpt-4o",  # Automatically selects OpenAI provider
            fence_output=True, # required by OpenAI models
            use_schema_constraints=False, # required by OpenAI models
        )

        print(f"result: {result}")
        return result

    @staticmethod
    def _build_examples():
        example_html_contents = read_html_file("how-to-evaluate-an-LLM-system.html")

        return [
            ExampleData(
                text=example_html_contents,
                extractions=[
                    Extraction(
                        extraction_class="authors",
                        extraction_text="Jem Joseph Elias, Karrtik Iyer",
                    ),
                    Extraction(
                        extraction_class="title",
                        extraction_text="How to evaluate an LLM system",
                    ),
                    Extraction(
                        extraction_class="publish_date",
                        extraction_text="2025-03-28",
                    ),
                    Extraction(
                        extraction_class="first_paragraph",
                        extraction_text="""Evaluating large language model (LLM) based applications is inherently challenging due to the unique nature of these systems. Unlike traditional software applications, where outputs are deterministic and predictable, LLMs generate outputs that can vary each time they are run, even with the same input. This variability arises from the probabilistic nature of these models, which means there is no single correct output for any given input. Consequently, testing LLM-based applications requires specialized evaluation techniques — known today as ‘evals’ — to ensure they meet performance and reliability standards.""",
                    ),
                    Extraction(
                        extraction_class="summary",
                        extraction_text="The article describes a guide to implementing AI evals, establishing why they're critical, identifying relevant metrics, among other topics",
                    ),
                ]
            )
        ]