# MotionRunIRL 🎮🤖

**Turn your body into a game controller!** Use your webcam to control games like Subway Surfers on Poki.com with simple gestures. No controllers needed – just move and play!

![Demo](https://via.placeholder.com/800x400?text=MotionRunIRL+Demo) *(Add a screenshot or GIF of the camera feed here)*

## What's This About? 🤔

Ever wanted to play games without touching your keyboard or mouse? MotionRunIRL lets you control games using your body's movements! It detects your pose with AI (thanks to MediaPipe) and translates it into keyboard presses. Perfect for fun, lazy gaming sessions or accessibility.

- **Horizontal Movement**: Lean left/right to move lanes.
- **Vertical Movement**: Jump or crouch to dodge/roll.
- **Start Game**: Join your hands to begin.

Built for browser games like Subway Surfers, but works with any game that uses arrow keys and space.

## Features ✨

- 🎥 **Real-time Pose Detection**: Tracks your body using your webcam.
- 🏃 **Gesture Controls**: Lean, jump, and crouch to play.
- 🛡️ **Smart Filtering**: Prevents accidental button spamming.
- 🎯 **Easy Setup**: Just run the script and play!
- 🌐 **Browser Compatible**: Works with Poki.com and similar sites.

## Requirements 🛠️

- **Python 3.8+** (Download from [python.org](https://www.python.org/downloads/))
- **Webcam** (Built-in or external)
- **Windows** (Tested on Windows 10/11)
- **Browser** (Chrome/Firefox for Poki.com)

## Installation 🚀

1. **Clone or Download** this repo:
   ```
   git clone https://github.com/yourusername/MotionRunIRL.git
   cd MotionRunIRL
   ```

2. **Install Dependencies**:
   ```
   pip install -r requirements.txt
   ```

   This installs MediaPipe (for pose detection), OpenCV (for camera), and PyAutoGUI (for controls).

3. **(Optional) Upgrade MediaPipe** for best performance:
   ```
   pip install mediapipe==0.10.14
   ```

That's it! You're ready.

## How to Use 🎮

1. **Open a Game**: Go to [Poki.com](https://poki.com), search for "Subway Surfers", and start playing. Click on the game window to focus it.

2. **Run the Script**:
   ```
   python main.py
   ```

3. **Calibrate & Play**:
   - A camera window will open showing your pose.
   - **Join your hands** (bring wrists close) for 1 second → Game starts (presses SPACE).
   - **Lean left/right** → Move left/right lanes.
   - **Jump** (raise shoulders) → Jump (UP arrow).
   - **Crouch** (lower below your standing line) → Roll (DOWN arrow).
   - Press 'Esc' or 'q' to stop.

### Tips for Best Experience 💡
- Stand 3-5 feet from the camera in good lighting.
- Keep your full body in view.
- Focus the browser window – if controls don't work, click the game again.
- Adjust your lean distance for comfort (the dead zone prevents tiny movements from triggering).

## How It Works (Under the Hood) 🔍

1. **Camera Input**: Captures video from your webcam.
2. **Pose Detection**: MediaPipe analyzes your body and finds key points (shoulders, hips, wrists).
3. **Gesture Recognition**: Calculates positions and detects movements/zones.
4. **Key Simulation**: PyAutoGUI sends keyboard presses to the focused window.
5. **Game Integration**: The game thinks you're pressing keys normally!

No data is sent online – everything runs locally on your machine.

## Troubleshooting 🐛

- **Camera not working?** Ensure no other apps are using it. Try `cv2.VideoCapture(1)` if you have multiple cameras.
- **Game not responding?** Make sure the browser is focused. Try pressing SPACE manually first.
- **Too sensitive?** Increase `DEAD_ZONE` in the code (e.g., to 0.1).
- **Errors?** Check Python version and reinstall dependencies.
- **Slow performance?** Lower camera resolution or close other apps.

## Contributing 🤝

Love this project? Want to add features (e.g., more games, better gestures)?

1. Fork this repo.
2. Create a branch: `git checkout -b my-feature`.
3. Make changes and test.
4. Submit a pull request!

Ideas: Support for more games, VR integration, or mobile camera.

## License 📄

MIT License – Free to use, modify, and share. See [LICENSE](LICENSE) for details.

## Credits 🙏

- **MediaPipe** by Google for pose detection.
- **PyAutoGUI** for keyboard simulation.
- Inspired by gesture-controlled games like Wii Fit.

---

**Have fun playing with motion!** If you build something cool, share it. 🚀

*Made with ❤️ for gamers who want to move.*