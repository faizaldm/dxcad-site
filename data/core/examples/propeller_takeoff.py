# SPDX-License-Identifier: Apache-2.0
"""A propeller aircraft's take-off, played by a motion timeline: spin up, taxi, rotate, climb.

The propeller spins up over three seconds; the aircraft then rolls down the
runway, its speed rising evenly from 0 to the take-off speed, lifts its nose
about its main wheels and climbs away along a straight path, the camera
following it. Every number is one typed here: nothing is worked out from
thrust, lift or weight. Play it with Model > Play Motion, Animate's motion
recipe or the web page's Play. Speeds are in mm a second.

Tags: assembly
"""

LENGTH = 6000.0  # the fuselage, nose to tail
SPAN = 9000.0  # the wing, tip to tip
HUB = 150.0  # the propeller hub's radius
BLADE = 2400.0  # the propeller, tip to tip

RUNWAY = 400000.0  # how far it rolls before it lifts its nose: 400 m
TAKE_OFF = 30000.0  # its speed at the end of the roll: 30 m/s
CLIMB = 600000.0  # how far it climbs along its path: 600 m
CLIMB_SPEED = 40000.0  # its speed at the end of the climb: 40 m/s
PITCH = 8.0  # how far it lifts its nose, degrees
SPIN_UP = 3.0  # how long the propeller takes to reach its speed, seconds

part("fuselage", make_box(LENGTH, 1000, 1000, origin=(0, -500, 600)), color="galvanised")
part("wing", make_box(1600, SPAN, 150, origin=(2000, -SPAN / 2, 1300)), color="dx-red")
part("tail", make_box(800, 2600, 100, origin=(LENGTH - 800, -1300, 1600)), color="dx-red")
hub = translate(rotate(make_cylinder(HUB, 400), (0, 0, 0), (0, 1, 0), -90), (0, 0, 1100))
blade = make_box(60, BLADE, 200, origin=(-260, -BLADE / 2, 1000))
part("propeller", fuse(hub, blade), color="hardware")

aircraft = ["fuselage", "wing", "tail", "propeller"]
spin("propeller", 2400, run_up=SPIN_UP)
move(aircraft, along=[(0, 0, 0), (-RUNWAY, 0, 0)], speeds=(0, TAKE_OFF))
lift_off = SPIN_UP + 2 * RUNWAY / TAKE_OFF
turn(aircraft, ((2600, 0, 0), (0, 1, 0)), PITCH, start=lift_off, length=2)
rise = CLIMB * math.sin(math.radians(PITCH))
run = CLIMB * math.cos(math.radians(PITCH))
move(aircraft, along=[(0, 0, 0), (-run, 0, rise)], speeds=(TAKE_OFF, CLIMB_SPEED), start=lift_off)
follow("fuselage")
