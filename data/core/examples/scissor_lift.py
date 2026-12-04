# SPDX-License-Identifier: Apache-2.0
"""A two-stage scissor lift, four loops closed by hinges and driven by one slider.

Each stage is two arms crossed and pinned at their middles. Arm A stands on
the ground's pin; arm B's foot rides on a block that slides along the ground,
and drive() slides it in, so the arms stand up. Stage two stands on stage
one's tops; its top arms meet the platform, one on the platform's pin and one
on a block sliding under it, and the platform slides straight up. The arms'
angles, the platform's height and the top block are written with no value and
solved for each place of the driving block: the platform's pin stands
2 x the root of (ARM squared less the feet's span squared) above the ground's.
`dxcad interference scissor_lift.py --motion 12` checks that nothing overlaps
as it rises.

Tags: assembly
"""

ARM = 400.0  # each arm, pin to pin
SPAN = 300.0  # the feet's span, ground pin to sliding block, as built
PIN = 5.0  # every pin's radius, and every hole's
RISE = math.sqrt(ARM**2 - SPAN**2)  # one stage's height as built


def ypin(x, z, y0, length):
    """A pin along y from y0, its axis through (x, z)."""
    return translate(rotate(make_cylinder(PIN, length), (0, 0, 0), (1, 0, 0), -90), (x, y0, z))


def arm(start, end, y0):
    """An arm in the x-z plane from `start` to `end`, 10 thick from y0, holed at ends and middle."""
    length = math.dist(start, end)
    bar = make_box(length + 20, 10, 20, origin=(-10, y0, -10))
    for x in (0, length / 2, length):
        bar = cut(bar, ypin(x, 0, y0, 10))
    angle = math.degrees(math.atan2(end[1] - start[1], end[0] - start[0]))
    return translate(rotate(bar, (0, 0, 0), (0, 1, 0), -angle), (start[0], 0, start[1]))


ground = make_box(SPAN + 200, 70, 5, origin=(-100, -20, -25))
ground = fuse(ground, make_box(30, 15, 40, origin=(-15, -20, -20)))
part("ground", fuse(ground, ypin(0, 0, -20, 30)), color="galvanised")
block = make_box(30, 15, 30, origin=(SPAN - 15, 25, -15))
part("bottom_block", fuse(block, ypin(SPAN, 0, 10, 25)), color="hardware")

part("arm_a", arm((0, 0), (SPAN, RISE), 0), color="dx-red")
part("arm_b", arm((SPAN, 0), (0, RISE), 10), color="dx-red")
part("arm_c", arm((0, RISE), (SPAN, 2 * RISE), 0), color="dx-red")
part("arm_d", arm((SPAN, RISE), (0, 2 * RISE), 10), color="dx-red")

top = 2 * RISE
platform = make_box(SPAN + 100, 80, 10, origin=(-50, -30, top + 20))
platform = fuse(platform, make_box(30, 15, 35, origin=(-15, 25, top - 15)))
part("platform", fuse(platform, ypin(0, top, 10, 25)), color="steel")
block = make_box(30, 15, 30, origin=(SPAN - 15, -25, top - 15))
part("top_block", fuse(block, ypin(SPAN, top, -25, 35)), color="hardware")

joint("arm_a", "hole 1", "ground", "cylinder 1", "hinge")
joint("bottom_block", ">X", "ground", ">X", "slider", 0, range=(-(SPAN - 50), 0))
joint("arm_b", "hole 3", "bottom_block", "cylinder 1", "hinge")
joint("arm_b", "hole 2", "arm_a", "hole 2", "hinge")
joint("arm_c", "hole 1", "arm_b", "hole 1", "hinge")
joint("arm_d", "hole 3", "arm_a", "hole 3", "hinge")
joint("arm_d", "hole 2", "arm_c", "hole 2", "hinge")
joint("platform", ">Z", "ground", ">Z", "slider")
joint("top_block", ">X", "platform", ">X", "slider")
joint("arm_d", "hole 1", "platform", "cylinder 1", "hinge")
joint("arm_c", "hole 3", "top_block", "cylinder 1", "hinge")
drive("bottom_block", -20)
