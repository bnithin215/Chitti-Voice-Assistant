# 🎙️ Chitti – Your Personal Voice Assistant

Chitti is a simple Python-based voice assistant that listens to your commands and performs actions like playing YouTube songs, telling the time, searching Wikipedia, cracking jokes, and opening apps like Chrome or VS Code.

---

## 🚀 Features
- 🎶 Play any song directly on YouTube  
- ⏰ Tell the current time  
- 📖 Answer "Who is ... ?" questions using Wikipedia  
- 😂 Tell random jokes  
- 🌐 Open Chrome browser  
- 💻 Open Visual Studio Code  
- 👋 Exit gracefully when you say "stop" or "exit"

---

## 🛠️ Tech Stack
- **Python 3.8+**
- [speech_recognition](https://pypi.org/project/SpeechRecognition/) – for speech-to-text  
- [pyttsx3](https://pypi.org/project/pyttsx3/) – for text-to-speech  
- [pywhatkit](https://pypi.org/project/pywhatkit/) – for YouTube playback  
- [wikipedia](https://pypi.org/project/wikipedia/) – for fetching information  
- [pyjokes](https://pypi.org/project/pyjokes/) – for jokes  

---

## ⚙️ Installation

Clone the repo and set up your environment:

```bash
git clone https://github.com/yourusername/chitti-assistant.git
cd chitti-assistant
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
pip install -r requirements.txt

▶️ Usage
▶️ python chitti.py
Say commands like:

"play perfect by ed sheeran" → plays song on YouTube

"what's the time" → tells the time

"who is elon musk" → fetches info from Wikipedia

"tell me a joke" → cracks a joke

"open chrome" → opens Google Chrome

"open vs code" → opens VS Code

"stop" or "exit" → quits the program



📂 Project Structure
chitti-assistant/
│── chitti.py          # Main assistant code
│── requirements.txt   # Dependencies
│── README.md          # Documentation
│── .gitignore         # Ignore venv, cache files, etc.


👨‍💻 Author

Built by Nithin with ❤️ using Python.
