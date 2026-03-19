class NewsArticle:

    def __init__(self, title, source, url, published_at, summary, score):
        self.title = title
        self.source = source
        self.url = url
        self.published_at = published_at
        self.summary = summary
        self.score = score

    def __str__(self):
        return f"{self.title} ({self.source}) {self.summary}"