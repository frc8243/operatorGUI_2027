# AstroCircuits Sidecar
# Start here: this draws the field. We will add to this file step by step.
from cmu_graphics import *
import ntcore

robot = ntcore.NetworkTableInstance.getDefault()
robot.startClient4('sidecar')
# robot.setServer('127.0.0.1')    # simulator
robot.setServerTeam(8243)     # real robot

table = robot.getTable('Sidecar')
sendSpot = table.getStringTopic('Spot').publish()
sendAlliance = table.getStringTopic('Alliance').publish()

robotHeard = table.getStringTopic('RobotHeard').subscribe('')

app.width = 1400
app.height = 800
app.background = 'firebrick'

# =========================================================
# STEP 1: DRAW THE FIELD
# (0, 0) is the top-left corner. x goes right, y goes down.
# =========================================================

# The grid

app.allianceColor = 'R'
app.clickColor = 'red'
sendAlliance.set('Red')
Rect(200, 400, 840, 160, fill='black', border='white', borderWidth=3)
Label('GRID', 620, 420, size=16, bold=True,fill='white')

Rect(325,480,100,50,fill='black',border='white',borderWidth=3,align='center')
AT1 = Label('ID 1',325,480,size=32,bold=True,fill='white')

Rect(625,480,100,50,fill='black',border='white',borderWidth=3,align='center')
AT2 = Label('ID 2',625,480,size=32,bold=True,fill='white')

Rect(925,480,100,50,fill='black',border='white',borderWidth=3,align='center')
AT3 = Label('ID 3',925,480,size=32,bold=True,fill='white')

spots = Group()

spot1 = Rect(225,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('1',225,300,size=32,bold=True)
spot2 = Rect(325,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('2',325,300,size=32,bold=True)
spot3 = Rect(425,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('3',425,300,size=32,bold=True)
spot4 = Rect(525,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('4',525,300,size=32,bold=True)
spot5 = Rect(625,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('5',625,300,size=32,bold=True)
spot6 = Rect(725,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('6',725,300,size=32,bold=True)
spot7 = Rect(825,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('7',825,300,size=32,bold=True)
spot8 = Rect(925,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('8',925,300,size=32,bold=True)
spot9 = Rect(1025,300,80,80,fill='white',border='black',borderWidth=3,align='center')
Label('9',1025,300,size=32,bold=True)
spots.add(spot1)
spots.add(spot2)
spots.add(spot3)
spots.add(spot4)
spots.add(spot5)
spots.add(spot6)
spots.add(spot7)
spots.add(spot8)
spots.add(spot9)

levels = Group()

high = Rect(1230,180,260,140,fill='white',border='black',borderWidth=3,align='center')
Label('HIGH',1230,180,size=50,bold=True)
mid = Rect(1230,360,260,140,fill='white',border='black',borderWidth=3,align='center')
Label('MID',1230,360,size=50,bold=True)
low = Rect(1230,540,260,140,fill='white',border='black',borderWidth=3,align='center')
Label('LOW',1230,540,size=50,bold=True)
levels.add(high)
levels.add(mid)
levels.add(low)


resetButton = Rect(100,300,150,150,fill='white',border='black',borderWidth=3,align='center')
Label('Reset',100,300,size=32,bold=True)

alliances = Group()
blue = Rect(425,625,250,100,fill='skyBlue',border='black',borderWidth=3,align='center')
Label('BLUE ALLIANCE',425,625,size=24,bold=True)
red = Rect(825,625,250,100,fill='lightCoral',border='black',borderWidth=3,align='center')
Label('RED ALLIANCE',825,625,size=24,bold=True)
alliances.add(blue)
alliances.add(red)



def onMousePress(mouseX, mouseY):
    if spot1.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            

        spot1.border=app.clickColor
        spot1.borderWidth=10
        sendSpot.set(f"Spot1{app.allianceColor}")

    if spot2.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot2.border=app.clickColor
        spot2.borderWidth=7
        sendSpot.set(f"Spot2{app.allianceColor}")

    if spot3.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot3.border=app.clickColor
        spot3.borderWidth=7
        sendSpot.set(f"Spot3{app.allianceColor}")

    if spot4.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot4.border=app.clickColor
        spot4.borderWidth=7
        sendSpot.set(f"Spot4{app.allianceColor}")

    if spot5.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot5.border=app.clickColor
        spot5.borderWidth=7
        sendSpot.set(f"Spot5{app.allianceColor}")

    if spot6.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot6.border=app.clickColor
        spot6.borderWidth=7
        sendSpot.set(f"Spot6{app.allianceColor}")

    if spot7.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot7.border=app.clickColor
        spot7.borderWidth=7
        sendSpot.set(f"Spot7{app.allianceColor}")

    if spot8.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot8.border=app.clickColor
        spot8.borderWidth=7
        sendSpot.set(f"Spot8{app.allianceColor}")

    if spot9.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
            
        
        spot9.border=app.clickColor
        spot9.borderWidth=7
        sendSpot.set(f"Spot9{app.allianceColor}")

    if high.hits(mouseX,mouseY):
        for shape in levels:
            shape.border='black'
            shape.borderWidth=3

        high.border=app.clickColor
        high.borderWidth=7
    if mid.hits(mouseX,mouseY):
        for shape in levels:
            shape.border='black'
            shape.borderWidth=3

        mid.border=app.clickColor
        mid.borderWidth=7
    if low.hits(mouseX,mouseY):
        for shape in levels:
            shape.border='black'
            shape.borderWidth=3

        low.border=app.clickColor
        low.borderWidth=7

    if resetButton.hits(mouseX,mouseY):
        for shape in spots:
            shape.border='black'
            shape.borderWidth=3
        for shape in levels:
            shape.border='black'
            shape.borderWidth=3
        sendSpot.set('')

    if blue.hits(mouseX,mouseY):
        for shape in alliances:
            shape.border='black'
            shape.borderWidth=3
        AT1.value = 'ID 6'
        AT2.value = 'ID 7'
        AT3.value = 'ID 8'
        app.allianceColor = 'B'
        app.clickColor = 'cornflowerBlue'
        app.background = 'powderBlue'
        blue.border=app.clickColor
        blue.borderWidth=7
        sendAlliance.set('Blue')

    if red.hits(mouseX,mouseY):
        for shape in alliances:
            shape.border='black'
            shape.borderWidth=3
        AT1.value = 'ID 1'
        AT2.value = 'ID 2'
        AT3.value = 'ID 3'
        app.allianceColor = 'R'
        app.clickColor = 'red'
        app.background = 'firebrick'
        red.border=app.clickColor
        red.borderWidth=7
        sendAlliance.set('Red')

heardLabel = Label('',625,540,size=20,fill='white')  # put it anywhere


def onStep():
    if robot.isConnected():
        heardLabel.value = 'Robot heard: ' + robotHeard.get()
    else:
        heardLabel.value = 'NOT connected'

cmu_graphics.run()
