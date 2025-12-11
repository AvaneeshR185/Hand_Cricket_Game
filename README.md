# 🏏 Cricket Game

## 📌 Overview
This is an interactive **Cricket Hand-Cricket Game** built in Python.  
The game uses:

- **pyttsx3** for text-to-speech commentary  
- **pygame** for audio clips  
- A virtual environment for clean package management

The match will be of 3 overs (18 balls) and will end if the batting side loses 2 wickets.

To make running the program easier, two launcher scripts are included:

- `run_windows.bat` → for **Windows**
- `run_linux_mac.sh` → for **macOS / Linux**

Both scripts automatically:
- Create a virtual environment (if not already created)
- Install required dependencies
- Run the cricket game

---

## 🚀 How to Run the Game

---

# ▶️ **For Windows Users**

### 1. Ensure you have **Python 3.8+** installed  
Check by running:

```
python --version
```

### 2. Place the following files in the same folder:
- `CricketGame.py`
- `run_windows.bat`
- Any audio files used by the program (`.mp3` files)

### 3. Run the game  
Double-click:

```
run_windows.bat
```

Or run it via terminal:

```
cmd /c run_windows.bat
```

### 4. That's it!  
The script will:
- Create a virtual environment: `.venv_cricket`
- Install `pyttsx3` and `pygame`
- Launch the game automatically

---

# ▶️ **For macOS & Linux Users**

### 1. Ensure you have **Python 3** and **Bash** installed  
Check:

```
python3 --version
bash --version
```

### 2. Place these files together:
- `CricketGame.py`
- `run_linux_mac.sh`

### 3. Make the script executable (only required once):

```
chmod +x run_linux_mac.sh
```

### 4. Run the game:

```
./run_linux_mac.sh
```

The script will:
- Create a virtual environment: `.venv_cricket`
- Install `pyttsx3`, `pygame`, and dependencies
- Run your cricket game

> 📝 **Note for Linux users:**  
> `pyttsx3` may require `espeak` installed:
> ```
> sudo apt install espeak
> ```

---

## 📂 Project Structure

```
CricketGame/
│
├── CricketGame.py
├── run_windows.bat
├── run_linux_mac.sh
└── audio/
    ├── Commentary for a six.mp3
    ├── Wicket commentary.mp3
    └── ...
```

---

## 🛠 Dependencies

The launcher scripts automatically install:

- `pyttsx3`
- `pygame`

No manual installation required.

---

## ❓ Troubleshooting

### ❗ TTS (speech) not playing?
- On Windows → script automatically uses `sapi5`
- On Linux → install `espeak`

### ❗ `pygame` audio not playing?
Ensure system audio output is enabled.

### ❗ Virtual environment not activating?
Run the script **from the same folder** as the program.

---

## Nothing is working ??
Just run the file in your code editor itself by installing manually the following modules using pip:
- `pyttsx3`
- `pygame`
- `random`
- `time`
