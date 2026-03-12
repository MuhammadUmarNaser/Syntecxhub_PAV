# Jarvis GUI Voice Assistant

A Windows-first desktop voice assistant built with `PyQt5`.

## Features

- Glassmorphism-style Jarvis GUI inspired by your design
- Animated voice wave visualization
- Text commands that work immediately
- Optional voice output with `pyttsx3`
- Optional voice input with `SpeechRecognition`
- Common desktop actions for Windows apps
- Web search and quick site launching
- Graceful fallback when audio dependencies are missing

## Supported Commands

- `help`
- `hello`
- `time`
- `date`
- `status`
- `check microphone`
- `open youtube`
- `open google`
- `open github`
- `open stackoverflow`
- `open notepad`
- `open calculator`
- `open command prompt`
- `open file explorer`
- `open paint`
- `search python tkinter`
- `clear`
- `exit`

## Setup

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

If you want microphone input, also install PyAudio:

```powershell
python -m pip install PyAudio
```

> If PyAudio fails to install on Windows, the app still runs in text-command mode and can still use voice output if `pyttsx3` works on your machine.

## Run

```powershell
python main.py
```

## Test

```powershell
python -m unittest discover -s tests -q
```

## Notes

- The app keeps UI responsive by using background threads for speech/listening tasks.
- Voice recognition depends on an available microphone and online Google speech recognition through `SpeechRecognition`.
- Text commands remain available, even if audio setup is incomplete.
