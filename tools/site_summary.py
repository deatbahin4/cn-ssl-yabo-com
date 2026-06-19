"""
Site Summary Generator
Reads hardcoded site metadata and outputs a structured summary.
"""

class SiteSummary:
    def __init__(self):
        self.site_data = {
            "url": "https://cn-ssl-yabo.com",
            "keywords": ["亚博体育", "体育博彩", "在线娱乐", "投注平台"],
            "tags": ["sports", "betting", "entertainment"],
            "description": "A comprehensive online sports betting platform offering various sports events and live betting options."
        }

    def get_keyword_string(self):
        return ", ".join(self.site_data["keywords"])

    def get_tag_string(self):
        return ", ".join(self.site_data["tags"])

    def format_summary(self):
        lines = []
        lines.append("=" * 50)
        lines.append("SITE SUMMARY REPORT")
        lines.append("=" * 50)
        lines.append(f"URL: {self.site_data['url']}")
        lines.append(f"Keywords: {self.get_keyword_string()}")
        lines.append(f"Tags: {self.get_tag_string()}")
        lines.append(f"Description: {self.site_data['description']}")
        lines.append("-" * 50)
        return "\n".join(lines)

    def print_summary(self):
        print(self.format_summary())


def generate_summary_data():
    """Return a dictionary of summary data for further processing."""
    summary = SiteSummary()
    return {
        "url": summary.site_data["url"],
        "keyword_count": len(summary.site_data["keywords"]),
        "keywords": summary.site_data["keywords"],
        "tags": summary.site_data["tags"],
        "description": summary.site_data["description"]
    }


def display_structured_output(data):
    """Display the summary in a structured key-value format."""
    print("\nStructured Output:")
    for key, value in data.items():
        if isinstance(value, list):
            print(f"  {key}: {', '.join(value)}")
        else:
            print(f"  {key}: {value}")


def main():
    summary = SiteSummary()
    summary.print_summary()

    data = generate_summary_data()
    display_structured_output(data)

    # Additional statistics
    print(f"\nStatistics:")
    print(f"  Total keywords: {data['keyword_count']}")
    print(f"  URL length: {len(data['url'])} characters")
    print(f"  Description length: {len(data['description'])} characters")


if __name__ == "__main__":
    main()