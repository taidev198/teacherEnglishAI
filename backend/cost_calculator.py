"""
OpenAI API Cost Calculator for teacherAI
Calculate monthly costs based on usage estimates
"""
from typing import Dict

# OpenAI Pricing (as of 2024 - verify at https://openai.com/pricing/)
PRICING = {
    "gpt-4o-mini": {
        "input": 0.15,  # per 1M tokens
        "output": 0.60  # per 1M tokens
    },
    "gpt-4": {
        "input": 30.00,  # per 1M tokens
        "output": 60.00  # per 1M tokens
    },
    "whisper": {
        "per_minute": 0.006  # per minute of audio
    },
    "tts": {
        "per_million_chars": 15.00  # per 1M characters
    }
}

# Average token usage per request (based on codebase analysis)
TOKEN_USAGE = {
    "chat": {
        "model": "gpt-4o-mini",
        "input": 300,
        "output": 150
    },
    "live_talk": {
        "model": "gpt-4",
        "input": 500,
        "output": 100
    },
    "exercise": {
        "model": "gpt-4o-mini",
        "input": 350,
        "output": 150
    },
    "read_aloud": {
        "model": "gpt-4o-mini",
        "input": 500,
        "output": 200
    },
    "summary": {
        "model": "gpt-4o-mini",
        "input": 750,
        "output": 300
    }
}

# Average audio/character usage
AUDIO_USAGE = {
    "whisper_minutes_per_transcription": 0.167,  # ~10 seconds
    "tts_chars_live_talk": 125,
    "tts_chars_feedback_en": 200,
    "tts_chars_feedback_vi": 150
}


def calculate_chatgpt_cost(
    chats: int = 0,
    live_talk_turns: int = 0,
    exercises: int = 0,
    read_aloud: int = 0,
    summaries: int = 0
) -> Dict[str, float]:
    """
    Calculate ChatGPT API costs
    
    Returns:
        dict with breakdown and total cost
    """
    costs = {
        "gpt-4o-mini": {"input": 0, "output": 0, "total": 0},
        "gpt-4": {"input": 0, "output": 0, "total": 0},
        "total": 0
    }
    
    # gpt-4o-mini usage
    gpt4o_mini_input = (
        chats * TOKEN_USAGE["chat"]["input"] +
        exercises * TOKEN_USAGE["exercise"]["input"] +
        read_aloud * TOKEN_USAGE["read_aloud"]["input"] +
        summaries * TOKEN_USAGE["summary"]["input"]
    )
    
    gpt4o_mini_output = (
        chats * TOKEN_USAGE["chat"]["output"] +
        exercises * TOKEN_USAGE["exercise"]["output"] +
        read_aloud * TOKEN_USAGE["read_aloud"]["output"] +
        summaries * TOKEN_USAGE["summary"]["output"]
    )
    
    # gpt-4 usage
    gpt4_input = live_talk_turns * TOKEN_USAGE["live_talk"]["input"]
    gpt4_output = live_talk_turns * TOKEN_USAGE["live_talk"]["output"]
    
    # Calculate costs
    costs["gpt-4o-mini"]["input"] = (gpt4o_mini_input / 1_000_000) * PRICING["gpt-4o-mini"]["input"]
    costs["gpt-4o-mini"]["output"] = (gpt4o_mini_output / 1_000_000) * PRICING["gpt-4o-mini"]["output"]
    costs["gpt-4o-mini"]["total"] = costs["gpt-4o-mini"]["input"] + costs["gpt-4o-mini"]["output"]
    
    costs["gpt-4"]["input"] = (gpt4_input / 1_000_000) * PRICING["gpt-4"]["input"]
    costs["gpt-4"]["output"] = (gpt4_output / 1_000_000) * PRICING["gpt-4"]["output"]
    costs["gpt-4"]["total"] = costs["gpt-4"]["input"] + costs["gpt-4"]["output"]
    
    costs["total"] = costs["gpt-4o-mini"]["total"] + costs["gpt-4"]["total"]
    
    return costs


def calculate_whisper_cost(
    live_talk_turns: int = 0,
    read_aloud_practices: int = 0
) -> float:
    """
    Calculate Whisper API costs
    
    Returns:
        total cost in USD
    """
    total_minutes = (
        (live_talk_turns + read_aloud_practices) * 
        AUDIO_USAGE["whisper_minutes_per_transcription"]
    )
    return total_minutes * PRICING["whisper"]["per_minute"]


def calculate_tts_cost(
    live_talk_turns: int = 0,
    read_aloud_practices: int = 0,
    cache_hit_rate: float = 0.5
) -> float:
    """
    Calculate TTS API costs
    
    Args:
        cache_hit_rate: Percentage of requests that hit cache (0.0 to 1.0)
    
    Returns:
        total cost in USD
    """
    total_chars = (
        live_talk_turns * AUDIO_USAGE["tts_chars_live_talk"] +
        read_aloud_practices * (AUDIO_USAGE["tts_chars_feedback_en"] + 
                               AUDIO_USAGE["tts_chars_feedback_vi"])
    )
    
    # Apply cache hit rate (only new generations cost money)
    new_chars = total_chars * (1 - cache_hit_rate)
    
    return (new_chars / 1_000_000) * PRICING["tts"]["per_million_chars"]


def calculate_total_cost(
    chats: int = 0,
    live_talk_turns: int = 0,
    exercises: int = 0,
    read_aloud: int = 0,
    summaries: int = 0,
    tts_cache_hit_rate: float = 0.5
) -> Dict[str, any]:
    """
    Calculate total monthly costs
    
    Returns:
        dict with detailed breakdown
    """
    chatgpt = calculate_chatgpt_cost(
        chats=chats,
        live_talk_turns=live_talk_turns,
        exercises=exercises,
        read_aloud=read_aloud,
        summaries=summaries
    )
    
    whisper = calculate_whisper_cost(
        live_talk_turns=live_talk_turns,
        read_aloud_practices=read_aloud
    )
    
    tts = calculate_tts_cost(
        live_talk_turns=live_talk_turns,
        read_aloud_practices=read_aloud,
        cache_hit_rate=tts_cache_hit_rate
    )
    
    total = chatgpt["total"] + whisper + tts
    
    return {
        "chatgpt": chatgpt,
        "whisper": whisper,
        "tts": tts,
        "total": total,
        "breakdown": {
            "chatgpt_percent": (chatgpt["total"] / total * 100) if total > 0 else 0,
            "whisper_percent": (whisper / total * 100) if total > 0 else 0,
            "tts_percent": (tts / total * 100) if total > 0 else 0
        }
    }


def print_cost_report(usage: Dict[str, int], cache_hit_rate: float = 0.5):
    """
    Print a formatted cost report
    """
    result = calculate_total_cost(
        chats=usage.get("chats", 0),
        live_talk_turns=usage.get("live_talk_turns", 0),
        exercises=usage.get("exercises", 0),
        read_aloud=usage.get("read_aloud", 0),
        summaries=usage.get("summaries", 0),
        tts_cache_hit_rate=cache_hit_rate
    )
    
    print("=" * 60)
    print("OpenAI API Cost Report - teacherAI")
    print("=" * 60)
    print(f"\nUsage:")
    print(f"  - Chat messages: {usage.get('chats', 0):,}")
    print(f"  - Live Talk turns: {usage.get('live_talk_turns', 0):,}")
    print(f"  - Exercise checks: {usage.get('exercises', 0):,}")
    print(f"  - Read-aloud practices: {usage.get('read_aloud', 0):,}")
    print(f"  - Session summaries: {usage.get('summaries', 0):,}")
    print(f"  - TTS cache hit rate: {cache_hit_rate * 100:.0f}%")
    
    print(f"\n{'Cost Breakdown':-^60}")
    print(f"\nChatGPT API:")
    print(f"  gpt-4o-mini:")
    print(f"    Input:  ${result['chatgpt']['gpt-4o-mini']['input']:.2f}")
    print(f"    Output: ${result['chatgpt']['gpt-4o-mini']['output']:.2f}")
    print(f"    Subtotal: ${result['chatgpt']['gpt-4o-mini']['total']:.2f}")
    print(f"  gpt-4:")
    print(f"    Input:  ${result['chatgpt']['gpt-4']['input']:.2f}")
    print(f"    Output: ${result['chatgpt']['gpt-4']['output']:.2f}")
    print(f"    Subtotal: ${result['chatgpt']['gpt-4']['total']:.2f}")
    print(f"  ChatGPT Total: ${result['chatgpt']['total']:.2f}")
    
    print(f"\nWhisper API:")
    print(f"  Total: ${result['whisper']:.2f}")
    
    print(f"\nTTS API:")
    print(f"  Total: ${result['tts']:.2f}")
    
    print(f"\n{'Total Monthly Cost':-^60}")
    print(f"  ${result['total']:.2f}")
    
    print(f"\nCost Distribution:")
    print(f"  ChatGPT: {result['breakdown']['chatgpt_percent']:.1f}%")
    print(f"  Whisper: {result['breakdown']['whisper_percent']:.1f}%")
    print(f"  TTS: {result['breakdown']['tts_percent']:.1f}%")
    print("=" * 60)


if __name__ == "__main__":
    # Example usage scenarios
    
    print("\n" + "=" * 60)
    print("SCENARIO 1: Small Scale (100 users/month)")
    print("=" * 60)
    print_cost_report({
        "chats": 500,
        "live_talk_turns": 500,  # 50 sessions × 10 turns
        "exercises": 200,
        "read_aloud": 300,
        "summaries": 50
    })
    
    print("\n\n" + "=" * 60)
    print("SCENARIO 2: Medium Scale (1,000 users/month)")
    print("=" * 60)
    print_cost_report({
        "chats": 5000,
        "live_talk_turns": 5000,  # 500 sessions × 10 turns
        "exercises": 2000,
        "read_aloud": 3000,
        "summaries": 500
    })
    
    print("\n\n" + "=" * 60)
    print("SCENARIO 3: Large Scale (10,000 users/month)")
    print("=" * 60)
    print_cost_report({
        "chats": 50000,
        "live_talk_turns": 50000,  # 5,000 sessions × 10 turns
        "exercises": 20000,
        "read_aloud": 30000,
        "summaries": 5000
    })
    
    print("\n\n" + "=" * 60)
    print("OPTIMIZED: Using gpt-4o-mini for Live Talk")
    print("=" * 60)
    print("\nNote: To calculate optimized costs, manually change")
    print("live_talk model to gpt-4o-mini in TOKEN_USAGE dict")
    print("=" * 60)

