# JSON to Text Extraction - Quick Reference Guide

## Overview
This toolkit helps you reduce LLM token consumption by 40-80% when processing JSON files by extracting only meaningful text and removing structural overhead (braces, quotes, colons, etc.).

## Installation
No external dependencies required - uses only Python standard library!

```bash
# Just copy the files to your project
json_to_text_extractor.py  # Main module
example_usage.py            # Usage examples
```

## Quick Start

```python
from json_to_text_extractor import SmartJSONExtractor

# Load your JSON
import json
with open('your_file.json', 'r') as f:
    data = json.load(f)

# Extract text with smart filtering
extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
text = extractor.extract(data)

# Send to LLM
print(text)  # Much smaller token count!
```

## Available Methods

### 1. **SmartJSONExtractor** (Recommended for most cases)
Best for: API responses, general JSON processing

```python
from json_to_text_extractor import SmartJSONExtractor

extractor = SmartJSONExtractor(
    skip_metadata=True,    # Skip metadata, version fields
    skip_ids=True,         # Skip ID, UUID fields
    skip_timestamps=True,  # Skip timestamp fields
    value_only_mode=False  # Set True for values only, no keys
)

text = extractor.extract(data)
# or
text = extractor.extract_from_file('data.json')
```

**Token Reduction:** 40-60%

---

### 2. **JSONToTextExtractor** (For custom control)
Best for: When you know exactly which fields matter

```python
from json_to_text_extractor import JSONToTextExtractor

# Option A: Exclude specific keys
extractor = JSONToTextExtractor(
    exclude_keys={'id', 'uuid', 'metadata', 'version'},
    separator=" | ",
    include_key_names=True
)

# Option B: Include only specific keys
extractor = JSONToTextExtractor(
    include_keys={'name', 'description', 'price', 'feedback'},
    separator="\n",
    include_key_names=True
)

# Option C: Limit depth for deeply nested JSON
extractor = JSONToTextExtractor(
    max_depth=3,  # Only go 3 levels deep
    include_key_names=False  # Values only
)

text = extractor.extract(data)
```

**Token Reduction:** 30-70% (depending on configuration)

---

### 3. **extract_text_only()** (Most aggressive)
Best for: When you only need pure content, no structure

```python
from json_to_text_extractor import extract_text_only

text = extract_text_only(data)
# Returns: "John Doe john@example.com New York Laptop Mouse"
```

**Token Reduction:** 60-80%

---

### 4. **json_to_natural_language()** (Human-readable)
Best for: Creating summaries, human-readable output

```python
from json_to_text_extractor import json_to_natural_language

text = json_to_natural_language(data)
# Returns: "Name is John Doe. Email is john@example.com. City is New York..."
```

**Token Reduction:** 20-40% (but more LLM-friendly)

---

### 5. **simple_flatten()** (Flattened key-value)
Best for: Debugging, understanding structure

```python
from json_to_text_extractor import simple_flatten

flat_dict = simple_flatten(data)
# Returns: {'user.name': 'John Doe', 'user.email': 'john@example.com', ...}

# Convert to text
text = "\n".join(f"{k}: {v}" for k, v in flat_dict.items())
```

**Token Reduction:** 0-20% (mainly for readability)

---

## Real-World Examples

### Example 1: API Response Processing
```python
from json_to_text_extractor import SmartJSONExtractor

# Your API response with lots of metadata
api_response = {...}  # 683 chars, ~170 tokens

extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True, skip_timestamps=True)
text = extractor.extract(api_response)
# Result: 277 chars, ~69 tokens (59% reduction!)
```

### Example 2: Product Catalog
```python
from json_to_text_extractor import JSONToTextExtractor

catalog = {...}  # 770 chars, ~192 tokens

# Only extract product info, skip IDs
extractor = JSONToTextExtractor(
    exclude_keys={'product_id', 'catalog_id', 'version'}
)
text = extractor.extract(catalog)
# Result: 420 chars, ~105 tokens (45% reduction!)
```

### Example 3: Customer Feedback
```python
from json_to_text_extractor import JSONToTextExtractor

feedback_data = {...}  # 599 chars

# Only extract feedback and ratings
extractor = JSONToTextExtractor(
    include_keys={'feedback', 'rating', 'customer_name'}
)
text = extractor.extract(feedback_data)
# Result: Much smaller, only relevant content!
```

### Example 4: Aggressive Extraction
```python
from json_to_text_extractor import extract_text_only

complex_json = {...}  # 392 chars

text = extract_text_only(complex_json)
# Result: 147 chars (62% reduction!)
# "This is the key information we need Additional context..."
```

---

## Choosing the Right Method

| Use Case | Method | Token Reduction | Preserves Structure |
|----------|--------|-----------------|---------------------|
| API responses | `SmartJSONExtractor` | 40-60% | Partial |
| Known important fields | `JSONToTextExtractor` with `include_keys` | 50-70% | Partial |
| Maximum reduction | `extract_text_only()` | 60-80% | No |
| LLM-friendly format | `json_to_natural_language()` | 20-40% | Yes |
| Custom filtering | `JSONToTextExtractor` with options | 30-70% | Configurable |

---

## Common Patterns

### Pattern 1: Skip Common Metadata
```python
extractor = SmartJSONExtractor(
    skip_metadata=True,
    skip_ids=True,
    skip_timestamps=True
)
```

### Pattern 2: Extract Only Business Data
```python
extractor = JSONToTextExtractor(
    include_keys={'name', 'description', 'price', 'status', 'feedback', 'comment'}
)
```

### Pattern 3: Values Only (No Keys)
```python
extractor = SmartJSONExtractor(
    skip_metadata=True,
    skip_ids=True,
    value_only_mode=True  # Just values!
)
```

### Pattern 4: Limit Depth for Large JSON
```python
extractor = JSONToTextExtractor(
    max_depth=2,  # Only 2 levels deep
    exclude_keys={'metadata', 'system'}
)
```

---

## Integration with LLMs

### Example: Using with OpenAI
```python
from json_to_text_extractor import SmartJSONExtractor
import openai

# Load and extract
extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
text = extractor.extract_from_file('large_data.json')

# Send to LLM
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "Analyze this data and provide insights."},
        {"role": "user", "content": text}  # Much smaller token count!
    ]
)
```

### Example: Using with Anthropic Claude
```python
from json_to_text_extractor import json_to_natural_language
import anthropic

# Convert to natural language
text = json_to_natural_language(your_json_data)

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-3-sonnet-20240229",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": f"Summarize this information: {text}"}
    ]
)
```

---

## Performance Tips

1. **Start with SmartJSONExtractor** - Works well for 80% of cases
2. **Use `include_keys` when possible** - Most efficient when you know what you need
3. **Set `max_depth`** - Prevents processing deeply nested structures you don't need
4. **Use `value_only_mode`** - When keys don't add value (e.g., well-known structure)
5. **Test different methods** - Run the examples to see which works best for your data

---

## Token Estimation

Rule of thumb: **1 token ≈ 4 characters**

```python
import json

original = json.dumps(your_data)
extracted = extractor.extract(your_data)

original_tokens = len(original) // 4
extracted_tokens = len(extracted) // 4
reduction = ((len(original) - len(extracted)) / len(original)) * 100

print(f"Original: ~{original_tokens} tokens")
print(f"Extracted: ~{extracted_tokens} tokens")
print(f"Reduction: {reduction:.1f}%")
```

---

## Advanced Usage

### Combining Multiple Strategies
```python
from json_to_text_extractor import JSONToTextExtractor, extract_text_only

# First pass: Remove metadata
extractor = JSONToTextExtractor(
    exclude_keys={'id', 'uuid', 'metadata', 'version', 'timestamp'}
)
intermediate = extractor.extract(data)

# Second pass: If still too large, extract text only
if len(intermediate) > 5000:
    final_text = extract_text_only(data)
else:
    final_text = intermediate
```

### Custom Post-Processing
```python
from json_to_text_extractor import SmartJSONExtractor

extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
text = extractor.extract(data)

# Further cleanup
text = text.replace('\n\n', '\n')  # Remove double newlines
text = ' '.join(text.split())      # Normalize whitespace
```

---

## Summary

✅ **Easy to use** - No dependencies, pure Python  
✅ **Flexible** - Multiple extraction strategies  
✅ **Effective** - 40-80% token reduction  
✅ **Fast** - Processes large JSON files quickly  
✅ **Customizable** - Fine-tune for your specific needs  

**Start here:** Use `SmartJSONExtractor` with default settings, then customize as needed!
