# SPDX-License-Identifier: Apache-2.0
"""A four-bar linkage, crank and rocker, its loop closed by a hinge and solved as the crank turns.

The ground carries two pins; the crank turns on one, the rocker swings on the
other, and the coupler joins the crank's end to the rocker's. The last joint
closes the loop: the coupler's and rocker's angles, written with no value, are
solved for every crank angle, positions only. Shortest plus longest is less
than the other two, and the shortest is the crank, so it turns all the way
round (Grashof). drive() turns the crank: Model > Play Motion, Animate's
motion recipe and the web page's Play.

Tags: assembly
"""

CRANK = 50.0  # A to B
COUPLER = 180.0  # B to C
ROCKER = 120.0  # D to C
GROUND = 200.0  # A to D
PIN = 4.0  # every pin's radius, and every hole's


def link(length, start, angle, z):
    bar = make_box(length + 20, 20, 5, origin=(-10, -10, z))
    bar = cut(bar, make_cylinder(PIN, 5, origin=(0, 0, z)))
    bar = cut(bar, make_cylinder(PIN, 5, origin=(length, 0, z)))
    bar = rotate(bar, (0, 0, 0), (0, 0, 1), angle)
    return translate(bar, (start[0], start[1], 0))


ground = make_box(GROUND + 40, 30, 5, origin=(-20, -15, -5))
ground = fuse(ground, make_cylinder(PIN, 30))
ground = fuse(ground, make_cylinder(PIN, 30, origin=(GROUND, 0, 0)))
part("ground", ground, color="galvanised")

# Built with the crank along x: C where the coupler's and rocker's circles meet, above.
reach = GROUND - CRANK
along = (COUPLER**2 - ROCKER**2 + reach**2) / (2 * reach)
cx, cy = CRANK + along, math.sqrt(COUPLER**2 - along**2)
part("crank", link(CRANK, (0, 0), 0, 10), color="dx-red")
coupler_angle = math.degrees(math.atan2(cy, cx - CRANK))
rocker_angle = math.degrees(math.atan2(cy, cx - GROUND))
part("coupler", link(COUPLER, (CRANK, 0), coupler_angle, 15), color="steel")
part("rocker", link(ROCKER, (GROUND, 0), rocker_angle, 10), color="navy")

joint("crank", "hole 1", "ground", "cylinder 1", "hinge", 0)
joint("coupler", "hole 1", "crank", "hole 2", "hinge")
joint("rocker", "hole 2", "ground", "cylinder 2", "hinge")
joint("coupler", "hole 2", "rocker", "hole 1", "hinge")
drive("crank", 10)
