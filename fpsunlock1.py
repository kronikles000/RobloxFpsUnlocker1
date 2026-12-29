import getpass as gp
import xml.etree.ElementTree as ET

def space():
    print("")

user = gp.getuser()

path = f"C:\\Users\\{user}\\AppData\\Local\\Roblox\\GlobalBasicSettings_13.xml"

tree = ET.parse(path)
root = tree.getroot()

while True:
    fps = root.find(".//*[@name='FramerateCap']")

    print(f"Current FPS Cap: {fps.text}")
    new_fps = input("Enter new FPS cap: ")
    fps.text = new_fps
    tree.write(path)
    space()
    print(f"New fps = {new_fps}")
    print("You may have to join and leave roblox to save changes")
    input("Press enter to change fps again or close this to quit")
    space()

# IF YOU CANT GET IT WORKING YOU CAN CHANGE YOUR FPS MANUALLY, GO TO THIS LINK HERE
#
#https://gist.github.com/kronikles000/d4088f63c6039ed3538f91451dbbacd4#file-gistfile1-txt