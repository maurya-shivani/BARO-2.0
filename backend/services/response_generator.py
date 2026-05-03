"""
Response Generator for BARO - Generates intelligent, contextual responses
based on user intent (sign language) and multi-modal detection context (emotion).
"""

from enum import Enum
import random
from backend.command import speak


class ResponseTone(Enum):
    """Tone of voice for responses"""
    NEUTRAL = "neutral"
    HAPPY = "happy"
    CALM = "calm"
    CONCERNED = "concerned"
    URGENT = "urgent"


# Templates for different sign language scenarios
SIGN_RESPONSES = {
    "HELP": [
        "They are asking for help.",
        "The person is signaling for help.",
        "They need assistance.",
    ],
    "HELLO": [
        "They are greeting you.",
        "The person says hello.",
        "They want to greet you.",
    ],
    "THANK": [
        "They are saying thank you.",
        "The person is expressing gratitude.",
        "They want to say thanks.",
    ],
    "THANK YOU": [
        "They are saying thank you.",
        "The person is expressing gratitude.",
        "They want to say thanks.",
    ],
    "YES": [
        "They are saying yes.",
        "The person agrees.",
        "They confirm positively.",
    ],
    "NO": [
        "They are saying no.",
        "The person disagrees.",
        "They decline.",
    ],
    "LOVE": [
        "They are expressing love.",
        "The person sends love.",
        "They want to show affection.",
    ],
    "I LOVE YOU": [
        "They are expressing love.",
        "The person sends love.",
        "They want to show affection.",
    ],
    "GOODBYE": [
        "They are saying goodbye.",
        "The person wants to leave.",
        "They are signaling farewell.",
    ],
    "BYE": [
        "They are saying goodbye.",
        "The person wants to leave.",
        "They are signaling farewell.",
    ],
    "SORRY": [
        "They are apologizing.",
        "The person is saying sorry.",
        "They express regret.",
    ],
    "PLEASE": [
        "They are saying please.",
        "The person is being polite.",
        "They are making a request.",
    ],
    "default": [
        "They are signing: {sign}",
        "The person shows: {sign}",
        "They signed: {sign}",
    ]
}


# Emotion-based responses
EMOTION_RESPONSES = {
    "happy": [
        "They look happy.",
        "The person seems joyful.",
        "They appear cheerful.",
    ],
    "sad": [
        "They look sad.",
        "The person seems upset.",
        "They appear down.",
    ],
    "angry": [
        "They look angry.",
        "The person seems frustrated.",
        "They appear upset.",
    ],
    "fear": [
        "They look scared.",
        "The person seems afraid.",
        "They appear frightened.",
    ],
    "surprise": [
        "They look surprised.",
        "The person seems shocked.",
        "They appear amazed.",
    ],
    "neutral": [
        "They look neutral.",
        "The person seems calm.",
        "They appear relaxed.",
    ],
    "disgust": [
        "They look disgusted.",
        "The person seems displeased.",
        "They appear uncomfortable.",
    ],
}


# Fusion rules: Combine Sign + Emotion for deeper understanding
FUSION_RULES = {
    # Sign + Emotion combinations for contextual responses
    ("HELP", "sad"): {
        "response": "They are asking for help and seem distressed. You should check on them.",
        "tone": ResponseTone.CONCERNED,
        "priority": "high"
    },
    ("HELP", "fear"): {
        "response": "URGENT: They are asking for help and look frightened. Immediate attention needed!",
        "tone": ResponseTone.URGENT,
        "priority": "critical"
    },
    ("HELP", "angry"): {
        "response": "They are asking for help and appear frustrated. Approach carefully.",
        "tone": ResponseTone.CONCERNED,
        "priority": "high"
    },
    ("HELP", "neutral"): {
        "response": "They are calmly asking for help.",
        "tone": ResponseTone.NEUTRAL,
        "priority": "medium"
    },
    ("HELLO", "happy"): {
        "response": "They greet you warmly with a smile!",
        "tone": ResponseTone.HAPPY,
        "priority": "low"
    },
    ("HELLO", "sad"): {
        "response": "They greet you but seem a bit down.",
        "tone": ResponseTone.CALM,
        "priority": "low"
    },
    ("THANK", "happy"): {
        "response": "They happily thank you!",
        "tone": ResponseTone.HAPPY,
        "priority": "low"
    },
    ("THANK", "sad"): {
        "response": "They thank you, though they still seem sad.",
        "tone": ResponseTone.CALM,
        "priority": "low"
    },
    ("THANK YOU", "happy"): {
        "response": "They happily thank you!",
        "tone": ResponseTone.HAPPY,
        "priority": "low"
    },
    ("THANK YOU", "sad"): {
        "response": "They thank you, though they still seem sad.",
        "tone": ResponseTone.CALM,
        "priority": "low"
    },
    ("LOVE", "happy"): {
        "response": "They express love joyfully!",
        "tone": ResponseTone.HAPPY,
        "priority": "low"
    },
    ("I LOVE YOU", "happy"): {
        "response": "They express love joyfully!",
        "tone": ResponseTone.HAPPY,
        "priority": "low"
    },
    ("SORRY", "sad"): {
        "response": "They apologize sincerely, seeming genuinely sorry.",
        "tone": ResponseTone.CALM,
        "priority": "low"
    },
    ("YES", "happy"): {
        "response": "They happily agree!",
        "tone": ResponseTone.HAPPY,
        "priority": "low"
    },
    ("NO", "angry"): {
        "response": "They refuse firmly, seeming frustrated.",
        "tone": ResponseTone.CALM,
        "priority": "medium"
    },
    ("GOODBYE", "sad"): {
        "response": "They say goodbye with a heavy heart.",
        "tone": ResponseTone.CALM,
        "priority": "low"
    },
    ("BYE", "sad"): {
        "response": "They say goodbye with a heavy heart.",
        "tone": ResponseTone.CALM,
        "priority": "low"
    },
}


def get_sign_response(sign: str) -> str:
    """Get a response based on sign language detection only"""
    sign_upper = sign.upper().strip()
    
    if sign_upper in SIGN_RESPONSES:
        return random.choice(SIGN_RESPONSES[sign_upper])
    else:
        return random.choice(SIGN_RESPONSES["default"]).format(sign=sign)


def get_emotion_response(emotion: str) -> str:
    """Get a response based on emotion detection only"""
    emotion_lower = emotion.lower().strip()
    
    if emotion_lower in EMOTION_RESPONSES:
        return random.choice(EMOTION_RESPONSES[emotion_lower])
    else:
        return f"They appear {emotion}."


def get_fusion_response(sign: str, emotion: str) -> dict:
    """
    Get a fused response combining sign language and emotion.
    Returns a dict with response, tone, and priority.
    """
    sign_upper = sign.upper().strip()
    emotion_lower = emotion.lower().strip()
    
    # Check for exact fusion match
    fusion_key = (sign_upper, emotion_lower)
    
    if fusion_key in FUSION_RULES:
        return FUSION_RULES[fusion_key]
    
    # No fusion match - generate combined response
    sign_response = get_sign_response(sign)
    emotion_response = get_emotion_response(emotion)
    
    # Smart combination based on emotion
    if emotion_lower == "happy":
        combined = f"{sign_response} {emotion_response}"
        tone = ResponseTone.HAPPY
        priority = "low"
    elif emotion_lower == "sad":
        combined = f"{sign_response} {emotion_response}"
        tone = ResponseTone.CALM
        priority = "medium"
    elif emotion_lower == "angry":
        combined = f"{sign_response} {emotion_response} They seem upset."
        tone = ResponseTone.CONCERNED
        priority = "medium"
    elif emotion_lower == "fear":
        combined = f"{sign_response} {emotion_response} They might need reassurance."
        tone = ResponseTone.CONCERNED
        priority = "high"
    else:
        combined = f"{sign_response} {emotion_response}"
        tone = ResponseTone.NEUTRAL
        priority = "low"
    
    return {
        "response": combined,
        "tone": tone,
        "priority": priority
    }


def detect_emotion_quick() -> str:
    """
    Quick emotion detection for fusion with sign language.
    Captures a single frame and returns detected emotion.
    """
    import cv2
    from deepface import DeepFace
    
    cap = cv2.VideoCapture(0)
    emotion = "neutral"
    
    try:
        for _ in range(5):  # Try up to 5 frames
            success, img = cap.read()
            if not success:
                continue
                
            try:
                result = DeepFace.analyze(
                    img,
                    actions=['emotion'],
                    enforce_detection=False,
                    silent=True
                )
                emotion = result[0]['dominant_emotion']
                break
            except:
                continue
    finally:
        cap.release()
    
    return emotion


def respond_to_sign(sign: str, auto_fusion: bool = True) -> str:
    """
    Main function to respond to sign language detection.
    
    Args:
        sign: The detected sign language gesture
        auto_fusion: If True, automatically detects emotion and fuses with sign
    
    Returns:
        The response string that was spoken
    """
    if auto_fusion:
        # Automatically detect emotion for fusion
        current_emotion = detect_emotion_quick()
        
        # Get fused response
        fusion_result = get_fusion_response(sign, current_emotion)
        response = fusion_result["response"]
        
        # Adjust speech based on priority/tone
        if fusion_result["priority"] == "critical":
            speak(f"Alert! {response}")
        elif fusion_result["priority"] == "high":
            speak(response)
        else:
            speak(response)
        
        print(f"[FUSION] Sign: {sign}, Emotion: {current_emotion}, Response: {response}")
        return response
    else:
        # Sign-only response
        response = get_sign_response(sign)
        speak(response)
        return response


def respond_to_emotion(emotion: str) -> str:
    """
    Respond to emotion detection (called from emotion_detection.py)
    """
    response = get_emotion_response(emotion)
    speak(response)
    return response


# Legacy compatibility - simple respond function
def respond(sign: str = None, emotion: str = None) -> str:
    """
    Universal respond function that handles sign, emotion, or both.
    """
    if sign and emotion:
        return respond_to_sign(sign, auto_fusion=False)  # Already have both
    elif sign:
        return respond_to_sign(sign, auto_fusion=True)   # Auto-fusion
    elif emotion:
        return respond_to_emotion(emotion)
    else:
        return "No input detected."
