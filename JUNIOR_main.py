################################################################################
# biblioteker
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Axis
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

################################################################################
# Importerer robotkjøringer
import Emil_none_drive
import Emil_red_drive
import Ahnay_blue_drive
import Ahnay_white_drive

################################################################################
# definisjoner
hub = PrimeHub(front_side=Axis.Y,top_side=Axis.Z)

farge_sensor = ColorSensor(Port.D)
left_motor  = Motor(Port.A,Direction.COUNTERCLOCKWISE)
right_motor   = Motor(Port.E)
robot  = DriveBase(left_motor,right_motor,wheel_diameter=88,axle_track=143)


################################################################################
# Hovedprogrammet
hub.speaker.beep(500,100)
    
while True:
    if Button.LEFT in hub.buttons.pressed():
        if farge_sensor.color() == Color.RED:
            EMIL_RED()
        if farge_sensor.color() == Color.BLUE:
            AHNAY_BLUE()
        if farge_sensor.color() == Color.WHITE:
            AHNAY_WHITE()
    if Button.RIGHT in hub.buttons.pressed():
        if farge_sensor.color() == Color.NONE:
            EMIL_NONE()
        
