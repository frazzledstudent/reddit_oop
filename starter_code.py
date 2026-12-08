import re
import nltk
from collections import Counter
from typing import Iterable, List

urls = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)

def clean_text(text):
 
    text = urls.sub(" ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()  


class RedditPost:

    text: str
    source: str
    cleaned: bool



    def __init__(self, text: str, source: str):
        # TODO: initialize attributes
        self.text = text
        self.source = source
        self.cleaned = False

    def clean_text(self):
        # TODO: clean self.text and update self.cleaned
        self.text = clean_text(self.text)
        self.cleaned = True

    def word_count(self):
        # TODO: return word count
        return len(self.text.split())

    def character_count(self):
        # TODO: return character count
        return len(self.text)

    def display(self):
        # TODO: print a summary without exposing full post text
        print(f"Post from '{self.source}': {self.word_count()} words, "
              f"{self.character_count()} characters, cleaned={self.cleaned}")


class RedditDataset:

    source: str
    posts: List[RedditPost]


    def __init__(self, source):
        # TODO: initialize source and posts
        self.source = source
        self.posts = []


    def load_from_file(self, filename):
        # TODO: read one post per non-empty line and create objects
        with open(filename, encoding="utf-8", newline="\n") as file:
            for line in file:
                if line.strip():
                    self.posts.append(RedditPost(line, self.source))

    def clean_posts(self):
        # TODO: clean, remove empty posts and deduplicate
        seen = set()
        kept = []
        for post in self.posts:
            post.clean_text()
            if not post.text:
                continue                      
            key = post.text.casefold()      
            if key in seen:
                continue
            seen.add(key)
            kept.append(post)
        self.posts = kept


    def post_count(self):
        # TODO: return number of posts
        return len(self.posts)

    def average_word_count(self):
        # TODO: return average word count, or 0 for an empty dataset
        if not self.posts:
            return 0
        return  sum(post.word_count() for post in self.posts) / len(self.posts)

    def average_character_count(self):
        # TODO: return average character count, or 0 for an empty dataset
        if not self.posts:
            return 0
        return sum(post.character_count() for post in self.posts) / len(self.posts)

    def longest_post(self):
        if not self.posts:
            return None
        return max(self.posts, key=lambda p: p.character_count())

    def shortest_post(self):
        # TODO: return the post with smallest character count, or None
        if not self.posts:
            return None
        return min(self.posts, key=lambda p: p.character_count())


class RedditAnalyzer:
    dataset_a: RedditDataset
    dataset_b: RedditDataset

    def __init__(self, dataset_a, dataset_b):
        # TODO: initialize attributes
        self.dataset_a = dataset_a
        self.dataset_b = dataset_b   

    def compare_post_counts(self):
        # TODO: return counts for both datasets
        return {self.dataset_a.source: self.dataset_a.post_count(),
                self.dataset_b.source: self.dataset_b.post_count()}

    def compare_average_word_count(self):
        # TODO: return averages for both datasets
        return {self.dataset_a.source: self.dataset_a.average_word_count(),
                self.dataset_b.source: self.dataset_b.average_word_count()}

    def compare_average_character_count(self):
        # TODO: return averages for both datasets
        return {self.dataset_a.source: self.dataset_a.average_word_count(),
                self.dataset_b.source: self.dataset_b.average_word_count()}

    def print_summary(self):
        counts = self.compare_post_counts()
        words = self.compare_average_word_count()
        chars = self.compare_average_character_count()
        
        for source in counts:
            print(f"The {source} dataset has {counts[source]} posts. "
                  f"On average, a post is {words[source]} words "
                  f"and {chars[source]} characters long.")
        for dataset in (self.dataset_a, self.dataset_b):
            longest = dataset.longest_post()
            shortest = dataset.shortest_post()
            if longest and shortest:
                print(f"The longest {dataset.source} post is "
                      f"{longest.character_count()} characters and the shortest "
                      f"is {shortest.character_count()}.")


if __name__ == "__main__":
    not_depression = RedditDataset("not depression fourm")
    not_depression.load_from_file("nondp_posts.tsv")
    not_depression.clean_posts()
    
    
    depressionfourm = RedditDataset("depression fourm")
    depressionfourm.load_from_file("dp_posts.tsv")
    depressionfourm.clean_posts()

    analyzer = RedditAnalyzer(depressionfourm, not_depression)
    analyzer.print_summary()