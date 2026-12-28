# SPDX-License-Identifier: Apache-2.0
"""A bracket of two plates, the upright welded to the base along both its sides.

The base plate carries two bolt holes and the upright stands across its middle.
weld() records the joint as data: a 5 mm fillet on both sides, process 135,
quality class C, placed where the two plates touch. It changes no shape and
draws nothing; `dxcad bom welded_bracket.py --welds` lists it, and symbols on a
drawing are placed by hand.

Tags: assembly
"""

BASE = 120.0  # the base plate's length
WIDTH = 80.0  # both plates' width
THICK = 10.0  # both plates' thickness
HEIGHT = 100.0  # the upright's height above the base
HOLE = 6.5  # the bolt holes' radius

base = make_box(BASE, WIDTH, THICK)
for x in (20.0, BASE - 20.0):
    base = cut(base, make_cylinder(HOLE, THICK, origin=(x, WIDTH / 2, 0)))
part("base", base, color="steel")
upright = make_box(THICK, WIDTH, HEIGHT, origin=((BASE - THICK) / 2, 0, THICK))
part("upright", upright, color="steel")

weld("base", "upright", "fillet", a=5, side="both", process="135", quality="C")
