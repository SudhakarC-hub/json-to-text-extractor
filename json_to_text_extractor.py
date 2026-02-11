"""
JSON to Text Extractor for LLM Token Optimization

This module provides utilities to extract meaningful text from complex JSON structures,
significantly reducing token count for LLM processing by removing structural overhead
(braces, quotes, colons, etc.) and focusing on actual content.
"""

import json
from typing import Any, List, Dict, Union, Set
from pathlib import Path


class JSONToTextExtractor:
    """Extract meaningful text from JSON while minimizing token count."""
    
    def __init__(
        self,
        exclude_keys: Set[str] = None,
        include_keys: Set[str] = None,
        max_depth: int = None,
        separator: str = " | ",
        include_key_names: bool = True
    ):
        """
        Initialize the extractor with configuration options.
        
        Args:
            exclude_keys: Set of keys to exclude from extraction
            include_keys: Set of keys to include (if set, only these keys are extracted)
            max_depth: Maximum depth to traverse in nested structures
            separator: Separator between key-value pairs
            include_key_names: Whether to include key names in output
        """
        self.exclude_keys = exclude_keys or set()
        self.include_keys = include_keys
        self.max_depth = max_depth
        self.separator = separator
        self.include_key_names = include_key_names
    
    def extract_from_file(self, json_file_path: str) -> str:
        """
        Extract text from a JSON file.
        
        Args:
            json_file_path: Path to the JSON file
            
        Returns:
            Extracted text string
        """
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return self.extract(data)
    
    def extract(self, data: Any, current_depth: int = 0) -> str:
        """
        Extract text from JSON data structure.
        
        Args:
            data: JSON data (dict, list, or primitive)
            current_depth: Current depth in the structure
            
        Returns:
            Extracted text string
        """
        if self.max_depth is not None and current_depth > self.max_depth:
            return ""
        
        if isinstance(data, dict):
            return self._extract_from_dict(data, current_depth)
        elif isinstance(data, list):
            return self._extract_from_list(data, current_depth)
        else:
            return self._extract_primitive(data)
    
    def _extract_from_dict(self, data: Dict, current_depth: int) -> str:
        """Extract text from dictionary."""
        parts = []
        
        for key, value in data.items():
            # Skip excluded keys
            if key in self.exclude_keys:
                continue
            
            # If include_keys is set, only process those keys
            if self.include_keys and key not in self.include_keys:
                continue
            
            extracted_value = self.extract(value, current_depth + 1)
            
            if extracted_value:
                if self.include_key_names:
                    parts.append(f"{key}: {extracted_value}")
                else:
                    parts.append(extracted_value)
        
        return self.separator.join(parts)
    
    def _extract_from_list(self, data: List, current_depth: int) -> str:
        """Extract text from list."""
        parts = []
        
        for item in data:
            extracted = self.extract(item, current_depth + 1)
            if extracted:
                parts.append(extracted)
        
        return self.separator.join(parts)
    
    def _extract_primitive(self, data: Any) -> str:
        """Extract text from primitive values."""
        if data is None:
            return ""
        elif isinstance(data, bool):
            return str(data).lower()
        elif isinstance(data, (int, float)):
            return str(data)
        elif isinstance(data, str):
            return data.strip()
        else:
            return str(data)


class SmartJSONExtractor:
    """
    Advanced extractor with smart filtering for common patterns.
    Useful for extracting only meaningful content from API responses.
    """
    
    def __init__(
        self,
        skip_metadata: bool = True,
        skip_ids: bool = True,
        skip_timestamps: bool = False,
        value_only_mode: bool = False
    ):
        """
        Initialize smart extractor.
        
        Args:
            skip_metadata: Skip common metadata fields
            skip_ids: Skip ID fields
            skip_timestamps: Skip timestamp fields
            value_only_mode: Extract only values, no keys
        """
        self.skip_metadata = skip_metadata
        self.skip_ids = skip_ids
        self.skip_timestamps = skip_timestamps
        self.value_only_mode = value_only_mode
        
        # Common metadata keys to skip
        self.metadata_keys = {
            'metadata', 'meta', '_metadata', 'system', '_system',
            'version', 'api_version', 'schema_version'
        }
        
        # Common ID patterns
        self.id_patterns = {'id', 'uuid', 'guid', '_id', 'object_id'}
        
        # Common timestamp patterns
        self.timestamp_patterns = {
            'created_at', 'updated_at', 'timestamp', 'date',
            'created', 'modified', 'deleted_at'
        }
    
    def should_skip_key(self, key: str) -> bool:
        """Determine if a key should be skipped."""
        key_lower = key.lower()
        
        if self.skip_metadata and key_lower in self.metadata_keys:
            return True
        
        if self.skip_ids and any(pattern in key_lower for pattern in self.id_patterns):
            return True
        
        if self.skip_timestamps and any(pattern in key_lower for pattern in self.timestamp_patterns):
            return True
        
        return False
    
    def extract(self, data: Any, indent_level: int = 0) -> str:
        """Extract text with smart filtering."""
        if isinstance(data, dict):
            return self._extract_dict(data, indent_level)
        elif isinstance(data, list):
            return self._extract_list(data, indent_level)
        else:
            return self._extract_value(data)
    
    def _extract_dict(self, data: Dict, indent_level: int) -> str:
        """Extract from dictionary with smart filtering."""
        lines = []
        
        for key, value in data.items():
            if self.should_skip_key(key):
                continue
            
            extracted = self.extract(value, indent_level + 1)
            
            if extracted:
                if self.value_only_mode:
                    lines.append(extracted)
                else:
                    lines.append(f"{key}: {extracted}")
        
        return "\n".join(lines) if lines else ""
    
    def _extract_list(self, data: List, indent_level: int) -> str:
        """Extract from list."""
        items = []
        
        for item in data:
            extracted = self.extract(item, indent_level)
            if extracted:
                items.append(extracted)
        
        return "\n".join(items) if items else ""
    
    def _extract_value(self, data: Any) -> str:
        """Extract primitive value."""
        if data is None or data == "":
            return ""
        return str(data).strip()
    
    def extract_from_file(self, json_file_path: str) -> str:
        """Extract from JSON file."""
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return self.extract(data)


def simple_flatten(data: Any, parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """
    Flatten nested JSON to a single-level dictionary.
    Useful for creating a flat key-value representation.
    
    Args:
        data: JSON data to flatten
        parent_key: Parent key for nested items
        sep: Separator for nested keys
        
    Returns:
        Flattened dictionary
    """
    items = []
    
    if isinstance(data, dict):
        for key, value in data.items():
            new_key = f"{parent_key}{sep}{key}" if parent_key else key
            items.extend(simple_flatten(value, new_key, sep=sep).items())
    elif isinstance(data, list):
        for i, value in enumerate(data):
            new_key = f"{parent_key}[{i}]"
            items.extend(simple_flatten(value, new_key, sep=sep).items())
    else:
        return {parent_key: data}
    
    return dict(items)


def extract_text_only(data: Any) -> str:
    """
    Extract only text values from JSON, ignoring all structure and keys.
    Most aggressive token reduction - extracts pure content only.
    
    Args:
        data: JSON data
        
    Returns:
        Space-separated text values
    """
    texts = []
    
    if isinstance(data, dict):
        for value in data.values():
            texts.append(extract_text_only(value))
    elif isinstance(data, list):
        for item in data:
            texts.append(extract_text_only(item))
    elif isinstance(data, str) and data.strip():
        texts.append(data.strip())
    
    return " ".join(filter(None, texts))


def json_to_natural_language(data: Any, depth: int = 0) -> str:
    """
    Convert JSON to natural language sentences.
    Creates human-readable text that's easier for LLMs to process.
    
    Args:
        data: JSON data
        depth: Current nesting depth
        
    Returns:
        Natural language representation
    """
    if isinstance(data, dict):
        sentences = []
        for key, value in data.items():
            key_readable = key.replace('_', ' ').replace('-', ' ').title()
            
            if isinstance(value, (dict, list)):
                nested = json_to_natural_language(value, depth + 1)
                sentences.append(f"{key_readable}: {nested}")
            else:
                if value is not None and value != "":
                    sentences.append(f"{key_readable} is {value}")
        
        return ". ".join(sentences)
    
    elif isinstance(data, list):
        if not data:
            return "empty list"
        
        # If list of primitives, join them
        if all(not isinstance(item, (dict, list)) for item in data):
            return ", ".join(str(item) for item in data if item is not None)
        
        # If list of objects, process each
        items = []
        for item in data:
            items.append(json_to_natural_language(item, depth + 1))
        return "; ".join(items)
    
    else:
        return str(data) if data is not None else ""


# Example usage and demonstrations
if __name__ == "__main__":
    # Sample complex JSON
    sample_json = {
        "id": "12345",
        "uuid": "abc-def-ghi",
        "created_at": "2024-01-01T00:00:00Z",
        "user": {
            "name": "John Doe",
            "email": "john@example.com",
            "age": 30,
            "address": {
                "street": "123 Main St",
                "city": "New York",
                "country": "USA"
            }
        },
        "orders": [
            {
                "order_id": "ORD001",
                "product": "Laptop",
                "price": 999.99,
                "quantity": 1
            },
            {
                "order_id": "ORD002",
                "product": "Mouse",
                "price": 29.99,
                "quantity": 2
            }
        ],
        "metadata": {
            "source": "api",
            "version": "1.0"
        }
    }
    
    print("=" * 80)
    print("ORIGINAL JSON SIZE:")
    original = json.dumps(sample_json)
    print(f"Characters: {len(original)}")
    print(f"Approx tokens: {len(original) // 4}")  # Rough estimate
    print()
    
    # Method 1: Basic extraction with key names
    print("=" * 80)
    print("METHOD 1: Basic Extraction (with key names)")
    print("=" * 80)
    extractor1 = JSONToTextExtractor()
    result1 = extractor1.extract(sample_json)
    print(result1)
    print(f"\nCharacters: {len(result1)}, Approx tokens: {len(result1) // 4}")
    print(f"Reduction: {((len(original) - len(result1)) / len(original) * 100):.1f}%")
    print()
    
    # Method 2: Smart extraction (skip IDs, metadata)
    print("=" * 80)
    print("METHOD 2: Smart Extraction (skip IDs, metadata)")
    print("=" * 80)
    extractor2 = SmartJSONExtractor(skip_metadata=True, skip_ids=True)
    result2 = extractor2.extract(sample_json)
    print(result2)
    print(f"\nCharacters: {len(result2)}, Approx tokens: {len(result2) // 4}")
    print(f"Reduction: {((len(original) - len(result2)) / len(original) * 100):.1f}%")
    print()
    
    # Method 3: Value-only mode
    print("=" * 80)
    print("METHOD 3: Value-Only Mode (most aggressive)")
    print("=" * 80)
    extractor3 = SmartJSONExtractor(skip_metadata=True, skip_ids=True, value_only_mode=True)
    result3 = extractor3.extract(sample_json)
    print(result3)
    print(f"\nCharacters: {len(result3)}, Approx tokens: {len(result3) // 4}")
    print(f"Reduction: {((len(original) - len(result3)) / len(original) * 100):.1f}%")
    print()
    
    # Method 4: Text only extraction
    print("=" * 80)
    print("METHOD 4: Text-Only Extraction")
    print("=" * 80)
    result4 = extract_text_only(sample_json)
    print(result4)
    print(f"\nCharacters: {len(result4)}, Approx tokens: {len(result4) // 4}")
    print(f"Reduction: {((len(original) - len(result4)) / len(original) * 100):.1f}%")
    print()
    
    # Method 5: Natural language
    print("=" * 80)
    print("METHOD 5: Natural Language Conversion")
    print("=" * 80)
    result5 = json_to_natural_language(sample_json)
    print(result5)
    print(f"\nCharacters: {len(result5)}, Approx tokens: {len(result5) // 4}")
    print(f"Reduction: {((len(original) - len(result5)) / len(original) * 100):.1f}%")
    print()
    
    # Method 6: Flattened representation
    print("=" * 80)
    print("METHOD 6: Flattened Key-Value Pairs")
    print("=" * 80)
    flattened = simple_flatten(sample_json)
    result6 = "\n".join(f"{k}: {v}" for k, v in flattened.items() if v is not None)
    print(result6)
    print(f"\nCharacters: {len(result6)}, Approx tokens: {len(result6) // 4}")
    print(f"Reduction: {((len(original) - len(result6)) / len(original) * 100):.1f}%")
