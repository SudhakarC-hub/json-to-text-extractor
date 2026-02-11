# JSON to Text Extractor

A Python toolkit to extract meaningful text from complex JSON files, reducing LLM token consumption by 40-80% by removing structural overhead (braces, quotes, colons, etc.) and focusing on actual content.

## 🎯 Problem Solved

When processing JSON files with LLMs, you pay for every character including:
- Structural characters: `{}[]":,`
- Metadata fields: IDs, timestamps, version numbers
- Nested structure overhead

This toolkit extracts only the meaningful content, dramatically reducing token count and costs.

## 📊 Results

**Token Reduction:** 40-80% depending on JSON structure and extraction method

Example with a typical API response:
- **Original:** 683 chars (~170 tokens)
- **After extraction:** 277 chars (~69 tokens)
- **Reduction:** 59.4%

## 🚀 Quick Start

```python
from json_to_text_extractor import SmartJSONExtractor
import json

# Load your JSON
with open('your_file.json', 'r') as f:
    data = json.load(f)

# Extract with smart filtering
extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
text = extractor.extract(data)

# Send to LLM - much smaller token count!
print(text)
```

## 📦 Installation

No external dependencies required! Uses only Python standard library.

```bash
# Clone the repository
git clone https://github.com/SudhakarC-hub/json-to-text-extractor.git
cd json-to-text-extractor

# That's it! No pip install needed.
# Works with Python 3.6+
```

## 🛠️ Available Methods

### 1. SmartJSONExtractor (Recommended)
Automatically filters out common metadata, IDs, and timestamps.

```python
from json_to_text_extractor import SmartJSONExtractor

extractor = SmartJSONExtractor(
    skip_metadata=True,    # Skip metadata, version fields
    skip_ids=True,         # Skip ID, UUID fields
    skip_timestamps=True,  # Skip timestamp fields
    value_only_mode=False  # Set True for values only
)

text = extractor.extract(data)
```

**Token Reduction:** 40-60%

### 2. JSONToTextExtractor (Custom Control)
Fine-tune exactly which fields to include or exclude.

```python
from json_to_text_extractor import JSONToTextExtractor

# Include only specific fields
extractor = JSONToTextExtractor(
    include_keys={'name', 'description', 'price', 'feedback'}
)

# Or exclude specific fields
extractor = JSONToTextExtractor(
    exclude_keys={'id', 'uuid', 'metadata', 'version'}
)

text = extractor.extract(data)
```

**Token Reduction:** 30-70%

### 3. extract_text_only() (Most Aggressive)
Extracts only text values, no keys or structure.

```python
from json_to_text_extractor import extract_text_only

text = extract_text_only(data)
# Returns: "John Doe john@example.com New York Laptop Mouse"
```

**Token Reduction:** 60-80%

### 4. json_to_natural_language() (Human-Readable)
Converts JSON to natural language sentences.

```python
from json_to_text_extractor import json_to_natural_language

text = json_to_natural_language(data)
# Returns: "Name is John Doe. Email is john@example.com..."
```

**Token Reduction:** 20-40% (but more LLM-friendly)

## 📚 Files Included

- **`json_to_text_extractor.py`** - Main module with all extraction methods
- **`example_usage.py`** - Practical examples demonstrating different strategies
- **`README_JSON_EXTRACTION.md`** - Comprehensive quick reference guide
- **`requirements.txt`** - Dependencies (none required!)

## 💡 Use Cases

### API Response Processing
```python
extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
text = extractor.extract(api_response)
# 59% token reduction
```

### Product Catalogs
```python
extractor = JSONToTextExtractor(
    exclude_keys={'product_id', 'catalog_id', 'version'}
)
text = extractor.extract(catalog)
# 45% token reduction
```

### Customer Feedback Analysis
```python
extractor = JSONToTextExtractor(
    include_keys={'feedback', 'rating', 'customer_name'}
)
text = extractor.extract(feedback_data)
# Extract only what matters
```

### Maximum Token Reduction
```python
text = extract_text_only(complex_json)
# 62% token reduction - pure content only
```

## 🔧 Integration with LLMs

### OpenAI Example
```python
from json_to_text_extractor import SmartJSONExtractor
import openai

extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
text = extractor.extract_from_file('large_data.json')

response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "Analyze this data."},
        {"role": "user", "content": text}  # Reduced tokens!
    ]
)
```

### Anthropic Claude Example
```python
from json_to_text_extractor import json_to_natural_language
import anthropic

text = json_to_natural_language(your_json_data)

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-3-sonnet-20240229",
    max_tokens=1024,
    messages=[{"role": "user", "content": f"Summarize: {text}"}]
)
```

## 📖 Documentation

See [`README_JSON_EXTRACTION.md`](README_JSON_EXTRACTION.md) for:
- Detailed method comparison
- Advanced usage patterns
- Performance tips
- Complete API reference

## 🎓 Examples

Run the examples to see all methods in action:

```bash
python3 example_usage.py
```

Or run the main module for a comprehensive demonstration:

```bash
python3 json_to_text_extractor.py
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new extraction strategies
- Improve documentation
- Add more examples

## 📄 License

MIT License - feel free to use in your projects!

## 🌟 Why Use This?

✅ **Save Money** - Reduce LLM API costs by 40-80%  
✅ **Faster Processing** - Smaller inputs = faster responses  
✅ **Better Results** - Less noise = more focused LLM analysis  
✅ **Zero Dependencies** - Pure Python, works anywhere  
✅ **Flexible** - Multiple strategies for different needs  
✅ **Easy to Use** - Simple API, works out of the box  

## 📊 Comparison Table

| Method | Token Reduction | Preserves Structure | Best For |
|--------|-----------------|---------------------|----------|
| SmartJSONExtractor | 40-60% | Partial | API responses |
| JSONToTextExtractor | 30-70% | Configurable | Custom filtering |
| extract_text_only() | 60-80% | No | Maximum reduction |
| json_to_natural_language() | 20-40% | Yes | LLM-friendly format |

## 🚦 Getting Started

1. **Clone the repo**
2. **Run examples:** `python3 example_usage.py`
3. **Choose your method** based on your needs
4. **Integrate** into your LLM workflow
5. **Save tokens!** 💰

---

**Questions?** Open an issue or check the detailed documentation in `README_JSON_EXTRACTION.md`
