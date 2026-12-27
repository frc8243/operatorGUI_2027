# Fake robot - stands in for the real robot code while we build the sidecar.
# Run this FIRST, then run your step file.  Stop it with Ctrl+C.
#
# It does the same job as Sidecar.java:
#   reads Spot and Level from the sidecar, then repeats them back
#   so the sidecar can show "Robot heard: ..."

import time
import ntcore

robot = ntcore.NetworkTableInstance.getDefault()
robot.startServer()  # the sidecar connects to this, like it would to the robot
print("Fake robot running. Waiting for the sidecar...")

table = robot.getTable("Sidecar")
spotFromApp = table.getStringTopic("Spot").subscribe("")
levelFromApp = table.getStringTopic("Level").subscribe("")
heardSpot = table.getStringTopic("RobotHeard").publish()
heardLevel = table.getStringTopic("RobotHeardLevel").publish()

lastSpot = ""
lastLevel = ""

while True:
    spot = spotFromApp.get()
    level = levelFromApp.get()

    heardSpot.set(spot)
    heardLevel.set(level)

    if spot != lastSpot or level != lastLevel:
        print("Robot got:", spot or "no spot", "/", level or "no level")
        lastSpot = spot
        lastLevel = level

    time.sleep(0.02)  # 50 times a second, like the real robot
