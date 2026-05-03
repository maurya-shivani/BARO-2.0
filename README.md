# BARO - Brain Assistant Resource Operator

BARO is an AI-powered voice assistant with face authentication, emotion detection, object detection, and sign language recognition capabilities. It features a modern web-based UI and responds to voice commands.

## Features

- **Face Authentication**: Secure face recognition for user authentication
- **Voice Commands**: Speech recognition and text-to-speech responses
- **Emotion Detection**: Real-time facial emotion analysis using DeepFace
- **Object Detection**: YOLO-based object recognition with voice feedback
- **Sign Language Recognition**: Hand gesture recognition for sign language interpretation
- **Web Integration**: Google, YouTube, and Wikipedia search capabilities
- **Modern UI**: Interactive web interface built with Eel

## Tech Stack

- **Backend**: Python, OpenCV, DeepFace, YOLO (Ultralytics), Pyttsx3, SpeechRecognition
- **Frontend**: HTML, CSS, JavaScript, Eel
- **ML/AI**: DeepFace, YOLO, CVZone (HandTracking & Classification)
- **Audio**: Pygame (sound effects)

## Installation

### Prerequisites

- Python 3.8+
- Webcam
- Microphone
- Windows OS (for SAPI5 voice)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/baro.git
cd baro
```

2. Create and activate virtual environment:
```bash
python -m venv envBARO
envBARO\Scripts\activate
```

3. Install dependencies:
```bash
pip install eel opencv-python deepface pyttsx3 speechrecognition pygame wikipedia pywhatkit ultralytics cvzone numpy
```

4. Download required model files:
   - YOLO model: Place `yolo26n.pt` in `backend/models/yolo/`
   - Sign Language model: Update path in `backend/services/sign_language.py`

## Usage

Run the assistant:

```bash
python run.py
```

Or directly:

```bash
python main.py
```

The application will:
1. Launch the web interface in Microsoft Edge
2. Perform face authentication
3. Start listening for voice commands

## Voice Commands

| Command | Action |
|---------|--------|
| "Wake up" / "Unlock" | Activate assistant |
| "Go to sleep" / "Sleep mode" | Deactivate assistant |
| "Hello" / "Hi" | Greeting |
| "What is your name" | Assistant introduction |
| "Who made you" | Creator information |
| "Google search [query]" | Search on Google |
| "YouTube [query]" | Search on YouTube |
| "Wikipedia [query]" | Search on Wikipedia |
| "Look" / "Emotion" | Start emotion detection |
| "What is this" | Start object detection |
| "Sign" | Start sign language recognition |
| "Time" / "Date" | Get current time and date |
| "Stop" / "Lock" | Exit assistant |

## Project Structure

```
BARO/
├── backend/
│   ├── auth/           # Face authentication
│   ├── command.py      # Voice command processing
│   ├── feature.py      # Search & utility features
│   ├── models/         # ML models
│   └── services/       # AI services (emotion, object, sign)
├── frontend/
│   ├── assets/         # Audio and images
│   ├── index.html      # Main UI
│   ├── style.css       # Styling
│   └── *.js            # Frontend logic
├── main.py             # Entry point
├── run.py              # Multi-process runner
└── README.md
```

## Sign Language Support

Recognized signs:
- Hello
- Help
- I Love You
- No
- Okay
- Thank You

## Emotions Detected

- Happy
- Sad
- Angry
- Surprise
- Fear
- Disgust
- Neutral

## Requirements

- Webcam for face auth, emotion & object detection
- Microphone for voice commands
- Windows OS recommended (uses SAPI5 TTS)

## License

[Your License Here]

## Acknowledgments

- DeepFace for emotion detection
- Ultralytics YOLO for object detection
- CVZone for hand tracking
- Eel for Python-JS bridge
