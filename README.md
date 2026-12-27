# AstroCircuits Sidecar

Touchscreen app for the operator. Tap a spot, the app sends it to the robot over NetworkTables, and the driver holds **X** to drive there.

- `sidecar.py`: the app (CMU Graphics)
- `fake_robot.py`: pretends to be the robot, for testing without one
- `build.bat`: turns the app into `Sidecar.exe` on Windows

---

## Working on the Mac

**First time on a computer** (in this folder):
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
In VS Code: **Cmd+Shift+P → Python: Select Interpreter → .venv**.

**Every time:** open the folder in VS Code and press ▶. The terminal line should start with `(.venv)`.

**Which robot it talks to** (top of `sidecar.py`, use one line):
```python
robot.setServer('127.0.0.1')    # simulator or fake_robot.py on this computer
robot.setServerTeam(8243)       # real robot
```

**When you're done:** commit and push in VS Code (Source Control tab).

---

## Making the Windows app

**First time on the Windows computer:**
1. Install **Python 3.13** from python.org. Newer versions may not work with the robot library (pyntcore) yet.
2. Install **Git** from git-scm.com.
3. Clone: `git clone https://github.com/frc8243/operatorGUI_2027.git`

**Every time you build:**
1. In the folder, run `git pull` to get the latest code from the Mac.
2. Check `sidecar.py` uses `setServerTeam(8243)`. (`build.bat` warns you if it doesn't.)
3. Double-click **`build.bat`**. The first run takes a few minutes. It sets everything up by itself.
4. A window opens on `dist\Sidecar`. Copy that **whole folder** to the driver station laptop.
5. On the laptop, right-click `Sidecar.exe` → **Send to → Desktop (create shortcut)**.

The driver station laptop does **not** need Python, Git or VS Code.

---

## If it doesn't work

| What you see | Fix |
|---|---|
| `Could not find Python 3.13` | Install Python 3.13 from python.org |
| "Windows protected your PC" | **More info → Run anyway**. The app isn't signed. |
| `Sidecar.exe` opens and closes right away | Run `build.bat console`, open the new exe, read the error |
| App says NOT connected | Laptop on the robot's network? Built with `setServerTeam(8243)`? |
| Robot heard the spot but won't move | The name doesn't match the Java (`OperatorGUI.java`), e.g. `'Spot3'` vs `'spot3'` |
| Changed the code but the exe didn't change | Rebuild, then copy the new `dist\Sidecar` folder again |
