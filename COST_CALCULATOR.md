# OpenAI API Cost Calculator for teacherAI

This document helps you estimate the monthly costs for running your commercial English learning platform using OpenAI APIs.

## Current OpenAI Pricing (as of 2024)

### 1. ChatGPT API (Chat Completions)

| Model | Input (per 1M tokens) | Output (per 1M tokens) |
|-------|---------------------|----------------------|
| **gpt-4o-mini** | $0.15 | $0.60 |
| **gpt-4** | $30.00 | $60.00 |

### 2. Whisper API (Speech-to-Text)

| Service | Price |
|---------|-------|
| **Whisper-1** | $0.006 per minute of audio |

### 3. TTS API (Text-to-Speech)

| Model | Price |
|-------|-------|
| **tts-1** | $15.00 per 1 million characters |

---

## Usage Patterns in Your Project

### A. ChatGPT Usage

#### 1. Chat with Coach Ivy (`/api/chat-teacher`)
- **Model**: `gpt-4o-mini`
- **Input tokens**: ~200-400 tokens (system prompt + user message)
- **Output tokens**: ~100-300 tokens (max_tokens=300)
- **Average**: 300 input + 150 output = 450 tokens per chat

#### 2. Live Talk (`/api/live-talk/turn`)
- **Model**: `gpt-4` (more expensive!)
- **Input tokens**: ~300-600 tokens (system prompt + conversation history + user message)
- **Output tokens**: ~50-150 tokens (max_tokens=150)
- **Average**: 500 input + 100 output = 600 tokens per turn

#### 3. Exercise Feedback (`/api/lesson/check-exercise`)
- **Model**: `gpt-4o-mini`
- **Input tokens**: ~250-400 tokens
- **Output tokens**: ~100-200 tokens (max_tokens=200)
- **Average**: 350 input + 150 output = 500 tokens per exercise

#### 4. Bilingual Feedback (`/api/speaking/read-aloud`)
- **Model**: `gpt-4o-mini`
- **Input tokens**: ~400-600 tokens (detailed prompt with accuracy data)
- **Output tokens**: ~150-300 tokens (max_tokens=300)
- **Average**: 500 input + 200 output = 700 tokens per feedback

#### 5. Session Summary (`/api/live-talk/end-session`)
- **Model**: `gpt-4o-mini`
- **Input tokens**: ~500-1000 tokens (full conversation history)
- **Output tokens**: ~200-400 tokens
- **Average**: 750 input + 300 output = 1050 tokens per summary

### B. Whisper Usage

#### Audio Transcription
- **Average audio length**: 5-15 seconds per user input
- **Average**: 10 seconds = 0.167 minutes per transcription
- Used in:
  - Live Talk: 1 transcription per turn
  - Read-Aloud: 1 transcription per practice
  - Free Speaking: 1 transcription per practice

### C. TTS Usage

#### Text-to-Speech Generation
- **Average text length**: 
  - Live Talk response: ~20-30 words = ~100-150 characters
  - Feedback (English): ~30-50 words = ~150-250 characters
  - Feedback (Vietnamese): ~20-40 words = ~100-200 characters
  - Vocabulary pronunciation: ~10-20 words = ~50-100 characters

**Note**: TTS is cached, so repeated text doesn't generate new costs.

---

## Cost Calculation Examples

### Scenario 1: Small Scale (100 active users/month)

#### Assumptions:
- **Chat messages**: 500 chats/month
- **Live Talk sessions**: 50 sessions/month, 10 turns each = 500 turns
- **Exercise checks**: 200 exercises/month
- **Read-aloud practices**: 300 practices/month
- **Session summaries**: 50 summaries/month

#### ChatGPT Costs:

**gpt-4o-mini usage:**
- Chat: 500 × 450 tokens = 225,000 tokens
- Exercises: 200 × 500 tokens = 100,000 tokens
- Read-aloud feedback: 300 × 700 tokens = 210,000 tokens
- Summaries: 50 × 1050 tokens = 52,500 tokens
- **Total gpt-4o-mini**: 587,500 tokens

**gpt-4 usage:**
- Live Talk: 500 × 600 tokens = 300,000 tokens

**Cost calculation:**
```
gpt-4o-mini:
  Input:  (587,500 × 0.5) × $0.15/1M = $0.044
  Output: (587,500 × 0.5) × $0.60/1M = $0.176
  Subtotal: $0.22

gpt-4:
  Input:  (300,000 × 0.83) × $30/1M = $7.47
  Output: (300,000 × 0.17) × $60/1M = $3.06
  Subtotal: $10.53

ChatGPT Total: $10.75/month
```

#### Whisper Costs:
- Live Talk: 500 transcriptions × 0.167 min = 83.5 minutes
- Read-aloud: 300 transcriptions × 0.167 min = 50 minutes
- **Total**: 133.5 minutes
- **Cost**: 133.5 × $0.006 = **$0.80/month**

#### TTS Costs:
- Live Talk: 500 responses × 125 chars = 62,500 chars
- Read-aloud EN: 300 × 200 chars = 60,000 chars
- Read-aloud VI: 300 × 150 chars = 45,000 chars
- **Total**: 167,500 characters (assuming 50% cache hit rate = 83,750 new)
- **Cost**: 0.08375M × $15 = **$1.26/month**

#### **Total Monthly Cost: $12.81**

---

### Scenario 2: Medium Scale (1,000 active users/month)

#### Assumptions:
- **Chat messages**: 5,000 chats/month
- **Live Talk sessions**: 500 sessions/month, 10 turns each = 5,000 turns
- **Exercise checks**: 2,000 exercises/month
- **Read-aloud practices**: 3,000 practices/month
- **Session summaries**: 500 summaries/month

#### ChatGPT Costs:

**gpt-4o-mini usage:**
- Chat: 5,000 × 450 = 2,250,000 tokens
- Exercises: 2,000 × 500 = 1,000,000 tokens
- Read-aloud: 3,000 × 700 = 2,100,000 tokens
- Summaries: 500 × 1050 = 525,000 tokens
- **Total**: 5,875,000 tokens

**gpt-4 usage:**
- Live Talk: 5,000 × 600 = 3,000,000 tokens

**Cost calculation:**
```
gpt-4o-mini:
  Input:  (5.875M × 0.5) × $0.15 = $0.44
  Output: (5.875M × 0.5) × $0.60 = $1.76
  Subtotal: $2.20

gpt-4:
  Input:  (3M × 0.83) × $30 = $74.70
  Output: (3M × 0.17) × $60 = $30.60
  Subtotal: $105.30

ChatGPT Total: $107.50/month
```

#### Whisper Costs:
- Live Talk: 5,000 × 0.167 = 835 minutes
- Read-aloud: 3,000 × 0.167 = 500 minutes
- **Total**: 1,335 minutes
- **Cost**: 1,335 × $0.006 = **$8.01/month**

#### TTS Costs:
- Live Talk: 5,000 × 125 = 625,000 chars
- Read-aloud EN: 3,000 × 200 = 600,000 chars
- Read-aloud VI: 3,000 × 150 = 450,000 chars
- **Total**: 1,675,000 chars (50% cache = 837,500 new)
- **Cost**: 0.8375M × $15 = **$12.56/month**

#### **Total Monthly Cost: $128.07**

---

### Scenario 3: Large Scale (10,000 active users/month)

#### Assumptions:
- **Chat messages**: 50,000 chats/month
- **Live Talk sessions**: 5,000 sessions/month, 10 turns each = 50,000 turns
- **Exercise checks**: 20,000 exercises/month
- **Read-aloud practices**: 30,000 practices/month
- **Session summaries**: 5,000 summaries/month

#### ChatGPT Costs:

**gpt-4o-mini usage:**
- Chat: 50,000 × 450 = 22,500,000 tokens
- Exercises: 20,000 × 500 = 10,000,000 tokens
- Read-aloud: 30,000 × 700 = 21,000,000 tokens
- Summaries: 5,000 × 1050 = 5,250,000 tokens
- **Total**: 58,750,000 tokens

**gpt-4 usage:**
- Live Talk: 50,000 × 600 = 30,000,000 tokens

**Cost calculation:**
```
gpt-4o-mini:
  Input:  (58.75M × 0.5) × $0.15 = $4.41
  Output: (58.75M × 0.5) × $0.60 = $17.64
  Subtotal: $22.05

gpt-4:
  Input:  (30M × 0.83) × $30 = $747.00
  Output: (30M × 0.17) × $60 = $306.00
  Subtotal: $1,053.00

ChatGPT Total: $1,075.05/month
```

#### Whisper Costs:
- Live Talk: 50,000 × 0.167 = 8,350 minutes
- Read-aloud: 30,000 × 0.167 = 5,000 minutes
- **Total**: 13,350 minutes
- **Cost**: 13,350 × $0.006 = **$80.10/month**

#### TTS Costs:
- Live Talk: 50,000 × 125 = 6,250,000 chars
- Read-aloud EN: 30,000 × 200 = 6,000,000 chars
- Read-aloud VI: 30,000 × 150 = 4,500,000 chars
- **Total**: 16,750,000 chars (50% cache = 8,375,000 new)
- **Cost**: 8.375M × $15 = **$125.63/month**

#### **Total Monthly Cost: $1,280.78**

---

## Cost Breakdown by Feature

### Per User Session (Average)

| Feature | Cost per Session |
|---------|-----------------|
| Chat message (gpt-4o-mini) | $0.0002 |
| Live Talk turn (gpt-4) | $0.021 |
| Exercise check | $0.0002 |
| Read-aloud practice | $0.0004 |
| Session summary | $0.0004 |

**Note**: Live Talk is the most expensive feature due to using gpt-4.

---

## Cost Optimization Strategies

### 1. **Switch Live Talk to gpt-4o-mini**
If you can accept slightly lower quality for live conversations:
- Current: $0.021 per turn
- With gpt-4o-mini: $0.0003 per turn
- **Savings**: ~98% reduction

**Example**: 5,000 turns/month
- Current: $105.30
- Optimized: $1.35
- **Savings: $103.95/month**

### 2. **Implement Response Caching**
Cache common responses and greetings:
- Can reduce TTS costs by 30-50%
- Reduces ChatGPT calls for repeated questions

### 3. **Optimize Token Usage**
- Shorten system prompts where possible
- Use shorter max_tokens for simple responses
- Batch similar requests

### 4. **Monitor and Set Limits**
- Set daily/monthly spending limits in OpenAI dashboard
- Implement rate limiting for users
- Alert on unusual usage spikes

### 5. **Consider Tiered Pricing**
- Free tier: Limited to gpt-4o-mini only
- Premium tier: Full access including gpt-4

---

## Interactive Cost Calculator

Use this formula to calculate your own costs:

```python
# ChatGPT Costs
gpt4o_mini_input_tokens = (chats * 300 + exercises * 350 + read_aloud * 500 + summaries * 750)
gpt4o_mini_output_tokens = (chats * 150 + exercises * 150 + read_aloud * 200 + summaries * 300)
gpt4_input_tokens = live_talk_turns * 500
gpt4_output_tokens = live_talk_turns * 100

chatgpt_cost = (
    (gpt4o_mini_input_tokens / 1_000_000) * 0.15 +
    (gpt4o_mini_output_tokens / 1_000_000) * 0.60 +
    (gpt4_input_tokens / 1_000_000) * 30.00 +
    (gpt4_output_tokens / 1_000_000) * 60.00
)

# Whisper Costs
whisper_minutes = (live_talk_turns + read_aloud_practices) * 0.167
whisper_cost = whisper_minutes * 0.006

# TTS Costs (assuming 50% cache hit)
tts_chars = (
    live_talk_turns * 125 +
    read_aloud_practices * 200 +  # English
    read_aloud_practices * 150    # Vietnamese
) * 0.5  # 50% cache hit rate
tts_cost = (tts_chars / 1_000_000) * 15.00

total_cost = chatgpt_cost + whisper_cost + tts_cost
```

---

## Monthly Cost Summary

| Scale | Users | ChatGPT | Whisper | TTS | **Total** |
|-------|-------|---------|---------|-----|-----------|
| Small | 100 | $10.75 | $0.80 | $1.26 | **$12.81** |
| Medium | 1,000 | $107.50 | $8.01 | $12.56 | **$128.07** |
| Large | 10,000 | $1,075.05 | $80.10 | $125.63 | **$1,280.78** |

### With Optimization (gpt-4o-mini for Live Talk)

| Scale | Users | ChatGPT | Whisper | TTS | **Total** |
|-------|-------|---------|---------|-----|-----------|
| Small | 100 | $1.57 | $0.80 | $1.26 | **$3.63** |
| Medium | 1,000 | $15.70 | $8.01 | $12.56 | **$36.27** |
| Large | 10,000 | $157.00 | $80.10 | $125.63 | **$362.73** |

---

## Important Notes

1. **Pricing may change**: OpenAI updates pricing periodically. Check [OpenAI Pricing](https://openai.com/pricing/) for latest rates.

2. **Token estimation**: Actual token counts may vary. Use OpenAI's tokenizer to get exact counts for your prompts.

3. **Cache effectiveness**: TTS caching can significantly reduce costs. Monitor your cache hit rate.

4. **Volume discounts**: Contact OpenAI for enterprise pricing if you expect high volume (>$1000/month).

5. **Free tier**: OpenAI offers $5 free credit for new accounts (one-time).

6. **Monitoring**: Set up usage alerts in OpenAI dashboard to avoid surprises.

---

## Next Steps

1. **Estimate your user base**: How many active users do you expect?
2. **Calculate usage**: Use the formulas above with your expected numbers
3. **Set budgets**: Configure spending limits in OpenAI dashboard
4. **Monitor**: Track actual usage vs. estimates
5. **Optimize**: Adjust models and caching based on real usage patterns

