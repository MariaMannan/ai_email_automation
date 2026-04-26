"""
Utility Functions - Helper functions for text processing,
clipboard operations, and general utilities.
"""

import pyperclip
from typing import Optional


def copy_to_clipboard(text: str) -> bool:
    """
    Copy text to system clipboard.
    
    Args:
        text: Text to copy
    
    Returns:
        True if successful, False otherwise
    """
    try:
        pyperclip.copy(text)
        return True
    except Exception as e:
        print(f"Error copying to clipboard: {e}")
        return False


def word_count(text: str) -> int:
    """
    Count words in text.
    
    Args:
        text: Input text
    
    Returns:
        Number of words
    """
    return len(text.split())


def character_count(text: str) -> int:
    """
    Count characters in text (excluding whitespace).
    
    Args:
        text: Input text
    
    Returns:
        Number of characters
    """
    return len(text.replace(" ", "").replace("\n", "").replace("\t", ""))


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate text to maximum length with suffix.
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        suffix: Suffix to add
    
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def format_email_display(email_text: str) -> str:
    """
    Format email text for display.
    
    Args:
        email_text: Raw email text
    
    Returns:
        Formatted email text
    """
    # Clean up excessive whitespace
    lines = email_text.split('\n')
    cleaned_lines = [line.rstrip() for line in lines]
    return '\n'.join(cleaned_lines).strip()


def validate_email_input(email_text: str) -> tuple[bool, str]:
    """
    Validate email input.
    
    Args:
        email_text: Email text to validate
    
    Returns:
        Tuple of (is_valid, message)
    """
    if not email_text or not email_text.strip():
        return False, "Email content cannot be empty."
    
    if len(email_text) < 10:
        return False, "Email seems too short. Please provide more context."
    
    if len(email_text) > 5000:
        return False, "Email is too long (max 5000 characters). Please shorten it."
    
    return True, "Valid"


def get_stats(original_email: str, generated_reply: str) -> dict:
    """
    Generate statistics about emails.
    
    Args:
        original_email: Customer's email
        generated_reply: AI-generated reply
    
    Returns:
        Dictionary with statistics
    """
    return {
        "original_words": word_count(original_email),
        "reply_words": word_count(generated_reply),
        "original_chars": character_count(original_email),
        "reply_chars": character_count(generated_reply)
    }


def get_example_email() -> str:
    """
    Get a dummy example email for testing.
    
    Returns:
        Example customer email
    """
    return """Hi,

I ordered a laptop from your store last week (Order #12345), and when it arrived, the screen was cracked. 
This is completely unacceptable. I paid good money for this product and expected it to arrive in perfect condition.

I need this resolved immediately. What are my options?

Thanks,
John"""


def get_business_benefits() -> list[str]:
    """
    Get list of business benefits for marketing section.
    
    Returns:
        List of benefits
    """
    return [
        "⚡ Respond to emails 10x faster - Save hours every week",
        "💰 Reduce support team workload by 40-60%",
        "😊 Improve customer satisfaction with consistent, professional responses",
        "🎯 Scale customer support without hiring more staff",
        "📊 Maintain quality across all customer interactions",
        "🔄 Adapt tone and style to match your brand voice"
    ]
