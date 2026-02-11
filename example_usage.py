"""
Example usage of JSON to Text Extractor
Demonstrates different extraction strategies for various use cases
"""

from json_to_text_extractor import (
    JSONToTextExtractor,
    SmartJSONExtractor,
    extract_text_only,
    json_to_natural_language,
    simple_flatten
)
import json


def example_1_api_response():
    """Example: Processing API response data"""
    print("\n" + "="*80)
    print("EXAMPLE 1: API Response Processing")
    print("="*80)
    
    api_response = {
        "status": "success",
        "request_id": "req_abc123",
        "timestamp": "2024-01-15T10:30:00Z",
        "data": {
            "customer": {
                "name": "Alice Johnson",
                "email": "alice@company.com",
                "subscription": "Premium",
                "account_status": "Active"
            },
            "recent_activity": [
                {
                    "action": "Logged in",
                    "description": "User accessed dashboard",
                    "timestamp": "2024-01-15T09:00:00Z"
                },
                {
                    "action": "Updated profile",
                    "description": "Changed notification preferences to email only",
                    "timestamp": "2024-01-15T09:15:00Z"
                }
            ]
        },
        "metadata": {
            "api_version": "2.0",
            "server": "prod-01"
        }
    }
    
    print("\nOriginal JSON:")
    original = json.dumps(api_response, indent=2)
    print(f"Size: {len(original)} chars (~{len(original)//4} tokens)\n")
    
    # Use SmartJSONExtractor to skip metadata and IDs
    extractor = SmartJSONExtractor(skip_metadata=True, skip_ids=True, skip_timestamps=True)
    result = extractor.extract(api_response)
    
    print("Extracted Text (Smart Mode):")
    print(result)
    print(f"\nSize: {len(result)} chars (~{len(result)//4} tokens)")
    print(f"Reduction: {((len(original) - len(result)) / len(original) * 100):.1f}%")


def example_2_product_catalog():
    """Example: Processing product catalog"""
    print("\n" + "="*80)
    print("EXAMPLE 2: Product Catalog Processing")
    print("="*80)
    
    catalog = {
        "catalog_id": "CAT2024",
        "version": "1.5",
        "products": [
            {
                "product_id": "PROD001",
                "name": "Wireless Headphones",
                "description": "High-quality noise-canceling headphones with 30-hour battery life",
                "category": "Electronics",
                "price": 199.99,
                "in_stock": True,
                "features": ["Bluetooth 5.0", "Active Noise Cancellation", "Foldable Design"]
            },
            {
                "product_id": "PROD002",
                "name": "Smart Watch",
                "description": "Fitness tracker with heart rate monitoring and GPS",
                "category": "Wearables",
                "price": 299.99,
                "in_stock": True,
                "features": ["Heart Rate Monitor", "GPS Tracking", "Water Resistant"]
            }
        ]
    }
    
    original = json.dumps(catalog, indent=2)
    print(f"\nOriginal size: {len(original)} chars (~{len(original)//4} tokens)\n")
    
    # Extract only specific fields we care about
    extractor = JSONToTextExtractor(
        exclude_keys={'product_id', 'catalog_id', 'version'},
        separator="\n",
        include_key_names=True
    )
    result = extractor.extract(catalog)
    
    print("Extracted Text (Selective Fields):")
    print(result)
    print(f"\nSize: {len(result)} chars (~{len(result)//4} tokens)")
    print(f"Reduction: {((len(original) - len(result)) / len(original) * 100):.1f}%")


def example_3_natural_language():
    """Example: Converting to natural language for better LLM understanding"""
    print("\n" + "="*80)
    print("EXAMPLE 3: Natural Language Conversion")
    print("="*80)
    
    data = {
        "employee": {
            "name": "Bob Smith",
            "department": "Engineering",
            "role": "Senior Developer",
            "years_of_experience": 8,
            "skills": ["Python", "JavaScript", "Docker", "Kubernetes"],
            "performance_rating": "Excellent"
        }
    }
    
    original = json.dumps(data, indent=2)
    print(f"\nOriginal size: {len(original)} chars\n")
    
    result = json_to_natural_language(data)
    
    print("Natural Language Output:")
    print(result)
    print(f"\nSize: {len(result)} chars (~{len(result)//4} tokens)")
    print(f"Reduction: {((len(original) - len(result)) / len(original) * 100):.1f}%")
    print("\nThis format is more natural for LLMs to understand and process!")


def example_4_custom_filtering():
    """Example: Custom filtering for specific use case"""
    print("\n" + "="*80)
    print("EXAMPLE 4: Custom Filtering - Extract Only Customer Feedback")
    print("="*80)
    
    feedback_data = {
        "survey_id": "SURV2024",
        "created_at": "2024-01-10",
        "responses": [
            {
                "response_id": "R001",
                "customer_name": "Jane Doe",
                "rating": 5,
                "feedback": "Excellent service! The team was very responsive and helpful.",
                "timestamp": "2024-01-10T14:30:00Z"
            },
            {
                "response_id": "R002",
                "customer_name": "John Smith",
                "rating": 4,
                "feedback": "Good experience overall, but delivery took longer than expected.",
                "timestamp": "2024-01-10T15:45:00Z"
            }
        ],
        "metadata": {
            "total_responses": 2,
            "average_rating": 4.5
        }
    }
    
    original = json.dumps(feedback_data, indent=2)
    print(f"\nOriginal size: {len(original)} chars\n")
    
    # Extract only feedback and ratings
    extractor = JSONToTextExtractor(
        include_keys={'feedback', 'rating', 'customer_name'},
        separator=" | ",
        include_key_names=True
    )
    result = extractor.extract(feedback_data)
    
    print("Extracted Feedback Only:")
    print(result)
    print(f"\nSize: {len(result)} chars (~{len(result)//4} tokens)")
    print(f"Reduction: {((len(original) - len(result)) / len(original) * 100):.1f}%")


def example_5_aggressive_extraction():
    """Example: Most aggressive extraction - text only"""
    print("\n" + "="*80)
    print("EXAMPLE 5: Aggressive Extraction - Pure Text Only")
    print("="*80)
    
    complex_data = {
        "id": "12345",
        "nested": {
            "level1": {
                "level2": {
                    "important_info": "This is the key information we need",
                    "another_field": "Additional context about the situation"
                }
            }
        },
        "list_data": [
            {"text": "First important point"},
            {"text": "Second important point"},
            {"text": "Third important point"}
        ]
    }
    
    original = json.dumps(complex_data, indent=2)
    print(f"\nOriginal size: {len(original)} chars\n")
    
    result = extract_text_only(complex_data)
    
    print("Pure Text Extraction:")
    print(result)
    print(f"\nSize: {len(result)} chars (~{len(result)//4} tokens)")
    print(f"Reduction: {((len(original) - len(result)) / len(original) * 100):.1f}%")
    print("\nUse this when you only need the actual content, no structure!")


if __name__ == "__main__":
    print("\n" + "="*80)
    print("JSON TO TEXT EXTRACTION - PRACTICAL EXAMPLES")
    print("="*80)
    
    example_1_api_response()
    example_2_product_catalog()
    example_3_natural_language()
    example_4_custom_filtering()
    example_5_aggressive_extraction()
    
    print("\n" + "="*80)
    print("SUMMARY")
    print("="*80)
    print("""
Choose the right extraction method based on your needs:

1. SmartJSONExtractor: Best for API responses, automatically skips IDs/metadata
2. JSONToTextExtractor with include_keys: When you know exactly what fields matter
3. json_to_natural_language(): For creating human-readable summaries
4. extract_text_only(): Most aggressive - when you only need pure content
5. Custom configuration: Mix and match options for your specific use case

Token savings typically range from 40% to 80% depending on JSON structure!
    """)
