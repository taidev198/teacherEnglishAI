# OpenAI API Usage in teacherAI Project

This document explains how the OpenAI API is integrated and used throughout the project.

## Overview

The project uses **3 main OpenAI services**:
1. **ChatGPT API** (Chat Completions) - For conversational AI and feedback
2. **Whisper API** (Speech-to-Text) - For transcribing user audio
3. **TTS API** (Text-to-Speech) - For generating speech audio

---

## 1. ChatGPT API (Chat Completions)

### Configuration
- **Default Model**: `gpt-4o-mini` (configured in `config.py`)
- **Live Talk Model**: `gpt-4` (used in `live_talk.py`)
- **Client**: Initialized in `backend/services/openai_service.py`

### Use Cases

#### A. Chat with Coach Ivy (`/api/chat-teacher`)
**Location**: `backend/routers/chat.py`

**Function**: `openai_service.chat_with_coach()`
- **Modes**:
  - `free_chat`: Casual conversation practice
  - `explain`: Explanation of English concepts
  - `speaking_feedback`: Feedback on speaking practice

**Example**:
```python
response = client.chat.completions.create(
    model=settings.openai_model_name,  # gpt-4o-mini
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": message}
    ],
    temperature=0.7,
    max_tokens=300
)
```

#### B. Live Talk Conversations (`/api/live-talk/turn`)
**Location**: `backend/routers/live_talk.py`

**Function**: Direct ChatGPT call in the router
- Uses `gpt-4` model for better conversation quality
- Maintains conversation history
- Supports different coach personas (Ivy, Leo)
- Includes topic context (daily_life, travel, work, hobbies)

**Example**:
```python
response = client.chat.completions.create(
    model="gpt-4",
    messages=chat_messages,  # Includes system prompt + history + user message
    max_tokens=150,
    temperature=0.7
)
```

#### C. Exercise Feedback (`/api/lesson/check-exercise`)
**Location**: `backend/routers/lesson.py`

**Function**: `openai_service.check_exercise_with_feedback()`
- Generates personalized feedback for exercise answers
- Provides explanations for correct/incorrect answers
- Returns emotion tags (praise/corrective) for avatar animation

**Example**:
```python
response = client.chat.completions.create(
    model=settings.openai_model_name,
    messages=[
        {"role": "system", "content": get_system_prompt("explain")},
        {"role": "user", "content": prompt}
    ],
    temperature=0.7,
    max_tokens=200
)
```

#### D. Bilingual Speaking Feedback (`/api/speaking/read-aloud`)
**Location**: `backend/routers/speaking.py`

**Function**: `openai_service.generate_bilingual_feedback()`
- Generates feedback in both English and Vietnamese
- Analyzes pronunciation accuracy
- Identifies tricky words the student struggled with
- Returns structured JSON with feedback_en, feedback_vi, tricky_words

**Example**:
```python
response = client.chat.completions.create(
    model=settings.openai_model_name,
    messages=[
        {"role": "system", "content": get_system_prompt("speaking_feedback")},
        {"role": "user", "content": prompt}
    ],
    temperature=0.7,
    max_tokens=300
)
```

#### E. Session Summary (`/api/live-talk/end-session`)
**Location**: `backend/routers/live_talk.py`

- Generates conversation summaries using ChatGPT
- Provides learning insights and suggestions

---

## 2. Whisper API (Speech-to-Text)

### Configuration
- **Model**: `whisper-1`
- **Function**: `openai_service.transcribe_audio()`

### Use Cases

#### A. Live Talk Transcription (`/api/live-talk/turn`)
- Transcribes user's voice input for real-time conversation
- Language: English (default)

#### B. Read-Aloud Evaluation (`/api/speaking/read-aloud`)
- Transcribes user's pronunciation practice
- Used to compare against expected text
- Calculates word-level accuracy

#### C. Free Speaking (`/api/speaking/free-speak`)
- Transcribes free-form speech for conversational practice

**Example**:
```python
response = client.audio.transcriptions.create(
    model="whisper-1",
    file=audio_file,
    language=language,  # "en" for English
    response_format="text"
)
```

---

## 3. TTS API (Text-to-Speech)

### Configuration
- **Model**: `tts-1` (configured in `config.py`)
- **Default Voice**: `nova` (configurable)
- **Available Voices**: alloy, echo, fable, onyx, nova, shimmer
- **Function**: `openai_service.generate_speech()`

### Features
- **Caching**: Audio files are cached by hash (text + voice)
- **Storage**: Saved in `backend/media/tts/` directory
- **Format**: MP3 files

### Use Cases

#### A. TTS Endpoint (`/api/tts`)
**Location**: `backend/routers/tts.py`
- Direct text-to-speech conversion
- Returns audio URL for playback

#### B. Live Talk Response (`/api/live-talk/turn`)
- Converts coach's text response to speech
- Uses coach-specific voice (Ivy: "nova", Leo: "alloy")

#### C. Speaking Feedback (`/api/speaking/read-aloud`)
- Generates TTS for both English and Vietnamese feedback
- English: "nova" voice
- Vietnamese: "alloy" voice

**Example**:
```python
response = client.audio.speech.create(
    model=settings.openai_tts_model,  # tts-1
    voice=voice,  # "nova", "alloy", etc.
    input=text,
    response_format="mp3"
)
```

---

## System Prompts & Personas

### Coach Ivy Base Prompt
Located in `backend/services/openai_service.py`:
- Friendly, encouraging, supportive personality
- Bilingual (English + Vietnamese)
- Concise responses (2-4 sentences)
- Focus on practical usage

### Coach Personas (Live Talk)
Located in `backend/routers/live_talk.py`:
- **Ivy**: Female coach, warm and encouraging
- **Leo**: Male coach, professional and supportive

### Mode-Specific Prompts
- `free_chat`: Casual conversation
- `explain`: Concept explanations
- `speaking_feedback`: Pronunciation feedback

---

## API Configuration

### Environment Variables (`.env`)
```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL_NAME=gpt-4o-mini
OPENAI_TTS_MODEL=tts-1
OPENAI_TTS_VOICE=nova
```

### Settings Class
Located in `backend/config.py`:
- Loads from `.env` file
- Provides default values
- Validates configuration on startup

---

## Error Handling

All OpenAI API calls are wrapped in try-catch blocks:
- Logs errors with context
- Returns user-friendly error messages
- Falls back to default responses when possible

---

## Cost Optimization

1. **TTS Caching**: Audio files are cached to avoid regenerating same text
2. **Token Limits**: 
   - Chat: 300 tokens (short responses)
   - Live Talk: 150 tokens (very concise)
   - Feedback: 200-300 tokens
3. **Model Selection**: Uses `gpt-4o-mini` for most tasks, `gpt-4` only for live conversations

---

## File Structure

```
backend/
├── services/
│   └── openai_service.py    # Main OpenAI service (ChatGPT, TTS, Whisper)
├── routers/
│   ├── chat.py              # Chat with Coach Ivy
│   ├── live_talk.py         # Real-time voice conversations
│   ├── lesson.py            # Exercise checking
│   ├── speaking.py          # Pronunciation evaluation
│   └── tts.py               # Text-to-speech endpoint
├── config.py                # OpenAI configuration
└── media/tts/               # Cached TTS audio files
```

---

## Summary

The OpenAI API is used for:
1. **Conversational AI** - Chat and live talk with AI teachers
2. **Speech Recognition** - Transcribing user audio
3. **Speech Synthesis** - Generating audio responses
4. **Intelligent Feedback** - Personalized learning feedback
5. **Exercise Evaluation** - Checking answers with explanations

All integrations are centralized in `openai_service.py` for easy maintenance and updates.

