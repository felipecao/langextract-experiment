from blog_post_data_extractor import BlogPostDataExtractor
from html import fetch_html


def main():
    print("Starting langextract-experiment...")
    extractor = BlogPostDataExtractor()
    extractor.extract_data(fetch_html("https://www.thoughtworks.com/insights/articles/how-ai-is-reshaping-it-operations"))

    print("Finished langextract-experiment.")

if __name__ == "__main__":
    main()
