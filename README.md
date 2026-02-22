# 📰 News Fetcher

A secure Python news fetcher that demonstrates proper API key handling and authentication.

## 🎓 What You'll Learn

- **API Key Security**: How to store and use API keys safely
- **Environment Variables**: Using `.env` files to manage secrets
- **Error Handling**: Handling network failures, rate limits, and invalid credentials
- **API Integration**: Making authenticated HTTP requests to third-party services

## 🔐 Security First!

This project teaches you the **RIGHT** way to handle API keys:

✅ **DO:**
- Store API keys in `.env` files
- Add `.env` to `.gitignore`
- Use environment variables in code
- Share `.env.example` templates

❌ **DON'T:**
- Hardcode API keys in your code
- Commit `.env` files to git
- Share API keys in public repos
- Print API keys to console

## 🚀 Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Your API Key

1. Visit [NewsAPI.org](https://newsapi.org/register)
2. Sign up for a **free account**
3. Copy your API key (it looks like: `1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p`)

### 3. Configure Your Environment

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your real API key
# Change: NEWS_API_KEY=your_api_key_here
# To: NEWS_API_KEY=1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p
```

**IMPORTANT:** Never commit the `.env` file! It's already in `.gitignore`.

### 4. Run the News Fetcher

```bash
python news_fetcher.py
```

## 📋 Features

- ✅ Fetch news by topic (technology, sports, business, health, science)
- ✅ Filter by country (US, UK, South Africa, etc.)
- ✅ Customizable number of articles
- ✅ Beautifully formatted output
- ✅ Save results to JSON
- ✅ Comprehensive error handling:
  - Invalid API keys
  - Rate limit exceeded
  - Network failures
  - Server errors
- ✅ Secure API key management

## 🎯 Usage Examples

### Basic Usage (Interactive)

```bash
python news_fetcher.py
```

Follow the prompts to select:
- Category (e.g., technology, sports, business)
- Country (e.g., us, gb, za)
- Number of articles

### Programmatic Usage

```python
from news_fetcher import NewsFetcher

# Initialize
fetcher = NewsFetcher()

# Fetch news
articles = fetcher.fetch_news(
    category="technology",
    country="za",  # South Africa
    max_articles=5
)

# Display
print(fetcher.format_articles(articles))

# Save
fetcher.save_to_file(articles)
```

## 🌍 Supported Countries

- 🇿🇦 South Africa (`za`)
- 🇺🇸 United States (`us`)
- 🇬🇧 United Kingdom (`gb`)
- 🇨🇦 Canada (`ca`)
- 🇦🇺 Australia (`au`)
- 🇮🇳 India (`in`)
- 🇳🇬 Nigeria (`ng`)
- 🇰🇪 Kenya (`ke`)

## 📚 Categories

- Technology
- Sports
- Business
- Health
- Science
- Entertainment
- General

## 📄 Output Format

Articles are displayed with:
- **Title**: Headline
- **Source**: News organization
- **Published Date**: When the article was published
- **Description**: Brief summary
- **URL**: Link to full article

Results are also saved to `news_articles.json` with structured data.

## ⚠️ Free Tier Limits

NewsAPI free tier includes:
- 100 requests per day
- 1 request per second
- Articles from last 30 days only
- Developer mode watermark

For production use, upgrade to a paid plan.

## 🐛 Troubleshooting

### "API key not found!"
- Make sure you created a `.env` file (not just `.env.example`)
- Check that your API key is in the `.env` file
- Verify the format: `NEWS_API_KEY=your_actual_key`

### "Authentication failed!"
- Your API key might be invalid or expired
- Get a new key from [NewsAPI.org](https://newsapi.org/register)

### "Rate limit exceeded!"
- You've made too many requests (100/day limit on free tier)
- Wait 24 hours or upgrade your plan

### "Network error!"
- Check your internet connection
- Make sure you can access newsapi.org in your browser

## 🎓 Learning Takeaways

After completing this project, you should understand:

1. **API Authentication**: How services verify your identity
2. **Environment Variables**: Separating configuration from code
3. **Security Best Practices**: Keeping secrets out of version control
4. **Error Handling**: Gracefully handling different failure scenarios
5. **HTTP Status Codes**: Understanding 200, 401, 429, 500, etc.
6. **Rate Limiting**: Why services limit requests and how to handle it

## 📝 License

MIT License - Feel free to learn from and modify this code!

## 🙏 Credits

- Powered by [NewsAPI.org](https://newsapi.org/)
- Built for educational purposes
