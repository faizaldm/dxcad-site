# SPDX-License-Identifier: Apache-2.0
"""A door on its hinge held by a folding stay, its loop closed by a hinge, solved as it opens.

The frame carries the door's hinge pin and the stay's pin behind it. The stay
is two arms joined at a knee: one turns on the frame's pin, the other on a pin
in the door. The knee's hinge closes the loop, so the arms' angles, written
with no value, are solved for every angle of the door, positions only. drive()
opens the door from shut to 85 degrees and it stops there, the stay nearly
straight. The stay hangs below the door.

Tags: assembly
"""

DOOR = 800.0  # the door's width, hinge to edge
FIX = 400.0  # how far along the door the stay is pinned
BEHIND = 300.0  # how far behind the hinge the stay's pin on the frame stands
STAY = 360.0  # each arm of the stay, pin to knee
PIN = 5.0  # every pin's radius, and every hole's


def link(start, end, z, thick):
    """A bar from `start` to `end` in plan, 20 wide, `thick` tall from z, holed at its ends."""
    length = math.dist(start, end)
    bar = make_box(length + 20, 20, thick, origin=(-10, -10, z))
    bar = cut(bar, make_cylinder(PIN, thick, origin=(0, 0, z)))
    bar = cut(bar, make_cylinder(PIN, thick, origin=(length, 0, z)))
    angle = math.degrees(math.atan2(end[1] - start[1], end[0] - start[0]))
    return translate(rotate(bar, (0, 0, 0), (0, 0, 1), angle), (start[0], start[1], 0))


hinge, anchor, fixed = (0.0, 0.0), (-50.0, -BEHIND), (FIX, 0.0)
frame = make_box(150, 450, 10, origin=(-100, -400, -10))
frame = fuse(frame, make_cylinder(PIN, 800, origin=(0, 0, 0)))
frame = fuse(frame, make_cylinder(PIN, 70, origin=(anchor[0], anchor[1], 0)))
part("frame", frame, color="galvanised")
door = link(hinge, (DOOR, 0.0), 100, 600)
part("door", cut(door, make_cylinder(PIN, 600, origin=(FIX, 0, 100))), color="steel")

# The knee where the two arms' circles meet, on the side away from the door.
gap = math.dist(anchor, fixed)
middle = ((anchor[0] + fixed[0]) / 2, (anchor[1] + fixed[1]) / 2)
off = math.sqrt(STAY**2 - (gap / 2) ** 2)
way = ((fixed[1] - anchor[1]) / gap, -(fixed[0] - anchor[0]) / gap)
knee = (middle[0] + off * way[0], middle[1] + off * way[1])
part("arm_frame", link(anchor, knee, 40, 8), color="dx-red")
part("arm_door", link(fixed, knee, 50, 8), color="dx-red")

joint("door", "hole 1", "frame", "cylinder 2", "hinge", 0, range=(0, 85))
joint("arm_frame", "hole 1", "frame", "cylinder 1", "hinge")
joint("arm_door", "hole 2", "door", "hole 2", "hinge")
joint("arm_door", "hole 1", "arm_frame", "hole 2", "hinge")
drive("door", 2)
