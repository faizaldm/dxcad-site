# SPDX-License-Identifier: Apache-2.0
"""A crank and slider, a piston's motion, its loop closed by a hinge and solved as the crank turns.

The crank turns on the ground's pin; the connecting rod joins its end to the
slider's pin, and the slider runs along the ground's rail. The last joint
closes the loop: the rod's angle and the slider's distance, written with no
value, are solved for every crank angle, positions only, so the slider stands
at crank x cos(angle) + the root of (rod squared less (crank x sin(angle))
squared) from the crank's pin. drive() turns the crank: Model > Play Motion,
Animate's motion recipe and the web page's Play.

Tags: assembly
"""

CRANK = 40.0  # the crank's pin to its end
ROD = 140.0  # the connecting rod, end to end
PIN = 4.0  # every pin's radius, and every hole's


def link(length, start, z):
    bar = make_box(length + 20, 20, 5, origin=(-10, -10, z))
    bar = cut(bar, make_cylinder(PIN, 5, origin=(0, 0, z)))
    bar = cut(bar, make_cylinder(PIN, 5, origin=(length, 0, z)))
    return translate(bar, (start, 0, 0))


ground = make_box(CRANK + ROD + 120, 40, 5, origin=(-60, -20, -5))
part("ground", fuse(ground, make_cylinder(PIN, 30)), color="galvanised")
part("crank", link(CRANK, 0, 10), color="dx-red")
part("rod", link(ROD, CRANK, 15), color="steel")
slider = make_box(40, 30, 10, origin=(CRANK + ROD - 20, -15, 0))
part("slider", fuse(slider, make_cylinder(PIN, 25, origin=(CRANK + ROD, 0, 10))), color="navy")

joint("crank", "hole 1", "ground", "cylinder 1", "hinge", 0)
joint("rod", "hole 1", "crank", "hole 2", "hinge")
joint("slider", ">X", "ground", ">X", "slider")
joint("rod", "hole 2", "slider", "cylinder 1", "hinge")
drive("crank", 10)
