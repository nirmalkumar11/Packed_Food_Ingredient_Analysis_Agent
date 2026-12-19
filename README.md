# Think Before You Eat

Point your camera at the ingredient list on a food package and find out what's actually in it.

**Don't Eat** reads the ingredients label with OCR, cleans up the text into a proper list of ingredients, and then uses a chain of AI agents to look up the known side effects of each one, with explanations and links to sources.

> ⚠️ **Disclaimer:** This project is for educational and informational purposes only. It is **not** medical or dietary advice. AI can make mistakes, so always double-check important information with a qualified professional.

---

## ✨ Features

- 📷 **Webcam capture**: take a photo of a food label right from your computer.
- 🔍 **OCR**: extracts the label text using [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR).
- 🧹 **Ingredient cleanup**: turns messy OCR text (typos, E-numbers, codes such as "Acidity Regulator-260") into a clean list of ingredient names.
- ✅ **Verification**: a second agent double-checks that each item really is a food ingredient.
- 🧪 **Side-effect research**: a third agent searches the web and reports side effects per ingredient, including how they relate to how long or how often you consume the product, plus case studies and links.
- 💬 **Chat-style web UI**: a mobile-sized chat interface with image attachments (see [Current status](#-current-status)).

---

## 🧠 How it works

```
 Webcam ──► PaddleOCR ──► Refiner agent ──► Checker agent ──► Search agent ──► Report
 (capture)   (label text)  (extract names)   (verify names)    (side effects)
```

The three agents are chained together as a [Google ADK](https://google.github.io/adk-docs/) `Workflow`, all powered by Gemini and sharing a DuckDuckGo-based web search tool:

| Agent | Role |
|-------|------|
| **refiner** | Takes the raw OCR text and extracts every ingredient name (including water, salt and sugar). It skips product names such as "chips" or "sauce". |
| **checker** | Verifies the refiner's list and fixes anything that isn't a real food ingredient. |
| **search_agent** | Searches the web for each verified ingredient and returns its side effects, explanations, timeline of use and case studies with links. |

---

## 📁 Project structure

```
.
├── Backend/
│   ├── app.py              # Webcam capture + OCR + runs the workflow (main entry point)
│   └── agent/
│       ├── agent.py        # The 3-agent ADK workflow + web_search tool
│       └── modelLoader.py  # Gemini model setup (retries, configurable model name)
├── Frontend/
│   ├── index.html          # Chat UI
│   ├── style.css           # UI styling
│   └── script.js           # Image attach / preview logic
├── requirements.txt        # Python dependencies
├── comands.txt             # Quick setup commands
└── sample image.jpeg       # Example food label to test with
```

---

## 🚀 Getting started

### Prerequisites

- Python **3.11**
- A webcam
- A free **Google AI Studio** API key: https://aistudio.google.com/apikey

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

### 2. Create a virtual environment

```bash
python3.11 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
pip install paddleocr paddlepaddle opencv-python
```

> `requirements.txt` covers the agent side (`google-adk`, `python-dotenv`, `ddgs`). The OCR script in `Backend/app.py` additionally needs PaddleOCR (with PaddlePaddle) and OpenCV, which are installed in the second command.

### 4. Add your API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_api_key_here

# Optional: choose a different Gemini model
# GEMINI_MODEL=gemini-2.5-flash
```

### 5. Run it

```bash
python3 Backend/app.py
```

1. A camera window opens. Hold the ingredient list up to the camera and press **`q`** to capture.
2. Press **`o`** to accept the photo, or **`n`** to retake it.
3. The text is extracted with OCR and passed through the agent pipeline.
4. The ingredient list and its side-effect report are printed in your terminal.

### Try the web UI

The front end is plain HTML/CSS/JS, so just open `Frontend/index.html` in your browser.

---

## 📝 Example

The repo includes `sample image.jpeg`, a photo of a tomato sauce sachet whose ingredients read:

> Water, Tomato Paste (29%), Sugar, Salt, Acidity Regulator-260, Stabilizer-1442 & 415, Onion Powder, Garlic Powder, Spice & Condiments and Preservatives (211).

The agents resolve codes like these into real ingredient names (for example, 260 → acetic acid, 211 → sodium benzoate) and report on each one.

---

## 🚧 Current status

This project is a work in progress:

- ✅ OCR → multi-agent ingredient research pipeline works from the command line (`Backend/app.py`).
- 🚧 The **web UI is not yet connected to the Python backend**. Image attach and preview work, but the chat messages are placeholders and the send button doesn't call the agents yet.

### Roadmap

- [ ] Add an API layer (e.g. FastAPI/Flask) between the UI and the agent pipeline
- [ ] Let users upload a photo from the browser instead of using the webcam
- [ ] Show the results in the chat UI
- [ ] Pin all dependencies in `requirements.txt` (including PaddleOCR and OpenCV)
- [ ] Add a risk summary or health score per product

---

## 🛠️ Tech stack

- **AI / Agents:** [Google ADK](https://google.github.io/adk-docs/), Gemini
- **OCR:** PaddleOCR
- **Computer vision:** OpenCV
- **Web search:** DDGS (DuckDuckGo)
- **Front end:** HTML, CSS, JavaScript, Bootstrap 4, Font Awesome

---

## 🤝 Contributing

Ideas, bug reports and pull requests are welcome. Feel free to open an issue.

