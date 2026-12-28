# SPDX-License-Identifier: Apache-2.0
"""A welded frame: two square hollow section posts on a base plate, a rail across their tops.

The posts and the rail are 50 x 50 x 4 SHS and the base is a 10 mm plate.
Each joint is welded all round. `dxcad bom welded_frame.py --cut-list` reads
each part's section from its cross-section: the plate as PL 10 x 200, the
posts as SHS 50 x 50 x 4, two off, and the rail the same section, its own
length. Every part is mild steel, DX-CAD's material for a part with none.

Tags: assembly
"""

SPAN = 600.0  # the base plate's and the rail's length
HEIGHT = 500.0  # each post's length, standing on the plate
SIDE = 50.0  # the hollow section's outside
WALL = 4.0  # the hollow section's wall
PLATE = 10.0  # the base plate's thickness
DEPTH = 200.0  # the base plate's width


def shs(length, origin, along):
    """A SIDE x SIDE x WALL hollow section `length` long from `origin`, along x or z."""
    x, y, z = origin
    if along == "x":
        outer = make_box(length, SIDE, SIDE, origin=(x, y, z))
        inner = make_box(length, SIDE - 2 * WALL, SIDE - 2 * WALL, origin=(x, y + WALL, z + WALL))
    else:
        outer = make_box(SIDE, SIDE, length, origin=(x, y, z))
        inner = make_box(SIDE - 2 * WALL, SIDE - 2 * WALL, length, origin=(x + WALL, y + WALL, z))
    return cut(outer, inner)


middle = (DEPTH - SIDE) / 2
part("base", make_box(SPAN, DEPTH, PLATE), color="steel")
part("post_left", shs(HEIGHT, (0, middle, PLATE), "z"), color="galvanised")
part("post_right", shs(HEIGHT, (SPAN - SIDE, middle, PLATE), "z"), color="galvanised")
part("rail", shs(SPAN, (0, middle, PLATE + HEIGHT), "x"), color="galvanised")

for post in ("post_left", "post_right"):
    weld("base", post, "fillet", a=3, all_round=True)
    weld(post, "rail", "fillet", a=3, all_round=True)
