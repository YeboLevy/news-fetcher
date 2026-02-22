#!/usr/bin/env python3
"""
News Fetcher - Securely fetch and display news headlines from NewsAPI

This script demonstrates proper API key security practices:
1. API keys are stored in .env files (NOT in code)
2. .env files are excluded from version control via .gitignore
3. Environment variables are loaded at runtime
4. Keys are never logged or printed to console

Author: Learning To Code
Date: 2026-02-22
"""

import os
import sys
import json
from datetime import datetime
from typing import Optional, Dict, List
import requests
from dotenv import load_dotenv


# ============================================================================
# API KEY SECURITY - WHY THIS MATTERS
# ============================================================================
#
# API keys are like passwords. If exposed, attackers can:
# - Use your quota/credits
# - Get your account banned
# - Access your data
# - Rack up charges on paid services
#
# NEVER hardcode API keys like this:
#     api_key = "abc123xyz"  # ❌ WRONG!
#
# ALWAYS use environment variables:
#     api_key = os.getenv("NEWS_API_KEY")  # ✅ CORRECT!
#
# The .env file is git-ignored, so your key stays safe.
# ============================================================================


# Load environment variables from .env file
# This must be called BEFORE accessing os.getenv()
load_dotenv()


class NewsAPIError(Exception):
    """Custom exception for NewsAPI-related errors"""
    pass


class NewsFetcher:
    """
    A class to fetch news articles from NewsAPI with proper error handling
    and security best practices.
    """

    # NewsAPI base URL
    BASE_URL = "https://newsapi.org/v2/top-headlines"

    # Supported categories (NewsAPI categories)
    VALID_CATEGORIES = [
        "technology", "sports", "business", "health",
        "science", "entertainment", "general"
    ]

    # Country codes (ISO 3166-1 alpha-2)
    VALID_COUNTRIES = {
        "za": "South Africa",
        "us": "United States",
        "gb": "United Kingdom",
        "ca": "Canada",
        "au": "Australia",
        "in": "India",
        "ng": "Nigeria",
        "ke": "Kenya"
    }

    def __init__(self):
        """
        Initialize the NewsFetcher and load the API key from environment.

        Raises:
            NewsAPIError: If API key is not found in environment
        """
        # SECURITY: Read API key from environment variable
        # This key comes from the .env file (which is git-ignored)
        self.api_key = os.getenv("NEWS_API_KEY")

        if not self.api_key:
            raise NewsAPIError(
                "❌ API key not found!\n\n"
                "Please follow these steps:\n"
                "1. Copy .env.example to .env\n"
                "2. Get your free API key from https://newsapi.org/register\n"
                "3. Add your key to the .env file\n"
                "4. NEVER commit the .env file to git!"
            )

        # Validate API key format (should be 32 alphanumeric characters)
        if len(self.api_key) != 32 or not self.api_key.isalnum():
            print("⚠️  Warning: API key format looks unusual. Make sure it's correct.")

    def fetch_news(
        self,
        category: str = "technology",
        country: str = "us",
        max_articles: int = 10
    ) -> List[Dict]:
        """
        Fetch news headlines from NewsAPI.

        Args:
            category: News category (technology, sports, business, etc.)
            country: Country code (us, gb, za, etc.)
            max_articles: Maximum number of articles to fetch (1-100)

        Returns:
            List of article dictionaries

        Raises:
            NewsAPIError: If API request fails
        """
        # Validate inputs
        category = category.lower()
        country = country.lower()

        if category not in self.VALID_CATEGORIES:
            raise NewsAPIError(
                f"Invalid category '{category}'. "
                f"Choose from: {', '.join(self.VALID_CATEGORIES)}"
            )

        if country not in self.VALID_COUNTRIES:
            raise NewsAPIError(
                f"Invalid country code '{country}'. "
                f"Choose from: {', '.join(self.VALID_COUNTRIES.keys())}"
            )

        if not 1 <= max_articles <= 100:
            raise NewsAPIError("max_articles must be between 1 and 100")

        # Build request parameters
        # SECURITY NOTE: API key is sent as a header (not in URL)
        # This is more secure as URLs can be logged
        params = {
            "category": category,
            "country": country,
            "pageSize": max_articles
        }

        headers = {
            "X-Api-Key": self.api_key,  # API key in header (secure)
            "User-Agent": "NewsFetcher/1.0"
        }

        try:
            print(f"📡 Fetching {category} news from {self.VALID_COUNTRIES[country]}...")

            # Make the API request
            response = requests.get(
                self.BASE_URL,
                params=params,
                headers=headers,
                timeout=10  # Prevent hanging forever
            )

            # Handle different HTTP status codes
            if response.status_code == 200:
                data = response.json()

                if data["status"] == "ok":
                    articles = data.get("articles", [])
                    print(f"✅ Successfully fetched {len(articles)} articles")
                    return articles
                else:
                    raise NewsAPIError(f"API returned error: {data.get('message', 'Unknown error')}")

            elif response.status_code == 401:
                # Invalid or missing API key
                raise NewsAPIError(
                    "❌ Authentication failed!\n"
                    "Your API key is invalid or expired.\n"
                    "Get a new key from https://newsapi.org/register"
                )

            elif response.status_code == 429:
                # Rate limit exceeded
                raise NewsAPIError(
                    "❌ Rate limit exceeded!\n"
                    "You've made too many requests. Free tier allows:\n"
                    "- 100 requests per day\n"
                    "- 1 request per second\n"
                    "Wait a bit and try again."
                )

            elif response.status_code == 426:
                # Upgrade required
                raise NewsAPIError(
                    "❌ Upgrade required!\n"
                    "This feature requires a paid NewsAPI subscription."
                )

            elif response.status_code >= 500:
                # Server error
                raise NewsAPIError(
                    f"❌ NewsAPI server error (HTTP {response.status_code})\n"
                    "The service might be down. Try again later."
                )

            else:
                # Unknown error
                raise NewsAPIError(
                    f"❌ Unexpected error (HTTP {response.status_code})\n"
                    f"Message: {response.text}"
                )

        except requests.exceptions.Timeout:
            raise NewsAPIError(
                "❌ Request timed out!\n"
                "Check your internet connection and try again."
            )

        except requests.exceptions.ConnectionError:
            raise NewsAPIError(
                "❌ Network error!\n"
                "Could not connect to NewsAPI. Check your internet connection."
            )

        except requests.exceptions.RequestException as e:
            raise NewsAPIError(f"❌ Request failed: {str(e)}")

    def format_articles(self, articles: List[Dict]) -> str:
        """
        Format articles into a readable string.

        Args:
            articles: List of article dictionaries from NewsAPI

        Returns:
            Formatted string representation
        """
        if not articles:
            return "No articles found."

        output = []
        output.append("\n" + "=" * 80)
        output.append(f"📰 NEWS ARTICLES ({len(articles)} found)")
        output.append("=" * 80 + "\n")

        for i, article in enumerate(articles, 1):
            # Extract article data with safe defaults
            title = article.get("title", "No title")
            source = article.get("source", {}).get("name", "Unknown source")
            published = article.get("publishedAt", "Unknown date")
            description = article.get("description", "No description available")
            url = article.get("url", "No URL")

            # Format published date
            try:
                dt = datetime.fromisoformat(published.replace("Z", "+00:00"))
                published = dt.strftime("%B %d, %Y at %I:%M %p")
            except (ValueError, AttributeError):
                pass  # Keep original format if parsing fails

            # Build article display
            output.append(f"[{i}] {title}")
            output.append(f"    📍 Source: {source}")
            output.append(f"    📅 Published: {published}")
            output.append(f"    📝 {description}")
            output.append(f"    🔗 {url}")
            output.append("")  # Blank line between articles

        return "\n".join(output)

    def save_to_file(self, articles: List[Dict], filename: str = "news_articles.json"):
        """
        Save articles to a JSON file.

        Args:
            articles: List of article dictionaries
            filename: Output filename (default: news_articles.json)
        """
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "fetched_at": datetime.now().isoformat(),
                        "count": len(articles),
                        "articles": articles
                    },
                    f,
                    indent=2,
                    ensure_ascii=False
                )
            print(f"💾 Saved {len(articles)} articles to {filename}")

        except IOError as e:
            print(f"⚠️  Warning: Could not save to file: {e}")


def main():
    """Main function to run the news fetcher"""

    print("=" * 80)
    print("📰 NEWS FETCHER - Powered by NewsAPI")
    print("=" * 80)
    print()

    try:
        # Initialize the fetcher
        # This will load and validate the API key from .env
        fetcher = NewsFetcher()

        # Interactive prompts for user input
        print("Available categories:")
        for i, cat in enumerate(NewsFetcher.VALID_CATEGORIES, 1):
            print(f"  {i}. {cat.capitalize()}")
        print()

        category = input("Enter category (default: technology): ").strip() or "technology"

        print("\nAvailable countries:")
        for code, name in NewsFetcher.VALID_COUNTRIES.items():
            print(f"  {code} - {name}")
        print()

        country = input("Enter country code (default: us): ").strip() or "us"

        max_articles_str = input("Number of articles (default: 10): ").strip() or "10"
        try:
            max_articles = int(max_articles_str)
        except ValueError:
            print("⚠️  Invalid number, using default (10)")
            max_articles = 10

        print()

        # Fetch the news
        articles = fetcher.fetch_news(
            category=category,
            country=country,
            max_articles=max_articles
        )

        # Display the results
        formatted = fetcher.format_articles(articles)
        print(formatted)

        # Save to file
        fetcher.save_to_file(articles)

        print("\n✨ Done! Check news_articles.json for the full data.")

    except NewsAPIError as e:
        print(f"\n{e}\n")
        sys.exit(1)

    except KeyboardInterrupt:
        print("\n\n⚠️  Cancelled by user")
        sys.exit(0)

    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
