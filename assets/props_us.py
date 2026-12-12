"""props_us.py: US everyday-life props for the Then-vs-Now animation lane (Sukka page).

Built from the stickman kit's own primitives (box / cyl / ball / tube / plane / text3d)
so they sit in the same toon style as the characters. Every prop is built around its
local origin, front facing -Y (toward the usual camera), then placed with at=/rot=.

Usage inside a story scene.py (run from the kit work dir, story elsewhere):

    import sys; sys.path.insert(0, "/home/hatch/workspace/then-vs-now/assets")
    from studio import *
    from props_us import tv_crt, sofa, smartphone, ...
    tv_crt(P(SET, 0, 1.2, 0))                 # placed prop, returns a group
    attach(smartphone(), teen, (0.30, -0.05, 1.05))   # held prop: list of objects at origin

Held props (smartphone, camera_film, game_controller, thumb) return a list of objects
built at the origin, ready for the scene's attach() helper. Everything else returns a
group empty already moved to `at`, so pop_in() / show_at() / prop_bounce() work on it.

Asset library for the lane: do not delete props when an episode ends, add new ones here
and push this file to github.com/kenyot-dev/man under assets/.
"""
import math
from studio import M, box, cyl, ball, plane, tube, text3d, group


def _place(objs, name, at, rot=0):
    g = group(objs, name)
    g.location = at
    if rot:
        g.rotation_euler = (0, 0, math.radians(rot))
    return g


# ---------------------------------------------------------------- screens & phones
def tv_crt(at, rot=0, screen="#8fd8ff", body="#5a4632"):
    """90s CRT television on a low stand, rabbit-ear antenna, glowing screen."""
    p = [box((0.9, 0.45, 0.08), (0, 0, 0.32), M("#6e5238", "wood"), bevel=0.02, name="tv_stand_top")]
    for sx in (-1, 1):
        for sy in (-1, 1):
            p.append(box((0.07, 0.07, 0.32), (0.38 * sx, 0.16 * sy, 0), M("#543e2a", "wood"), name="tv_leg"))
    p.append(box((0.68, 0.5, 0.54), (0, 0.02, 0.40), M(body, "paint"), bevel=0.05, name="tv_body"))
    p.append(plane((0.52, 0.4), (-0.04, -0.245, 0.67), M(screen, "glow"), rot=(90, 0, 0), name="tv_screen"))
    for i, dz in enumerate((0.82, 0.68)):
        p.append(cyl(0.028, 0.03, (0.28, -0.24, dz), M("#2b2d33", "metal"), axis="Y", name="tv_knob"))
    p.append(tube([(0, 0.05, 0.94), (-0.34, 0.1, 1.42)], 0.008, M("#9aa0a6", "metal"), name="antenna_l"))
    p.append(tube([(0, 0.05, 0.94), (0.3, 0.12, 1.38)], 0.008, M("#9aa0a6", "metal"), name="antenna_r"))
    p.append(ball(0.02, (-0.34, 0.1, 1.42), M("#c0392b", "paint"), name="antenna_tip"))
    return _place(p, "tv_crt", at, rot)


def tv_flat(at, rot=0, screen="#8fd8ff", w=1.25):
    """Modern flat TV on a stand."""
    h = w * 0.56
    p = [box((w * 0.7, 0.3, 0.05), (0, 0, 0.0), M("#2b2d33", "metal"), bevel=0.02, name="tvf_base"),
         box((0.12, 0.06, 0.3), (0, 0.05, 0.05), M("#2b2d33", "metal"), name="tvf_neck"),
         box((w, 0.05, h), (0, 0, 0.35), M("#16181b", "metal", rough=0.3), bevel=0.015, name="tvf_panel"),
         plane((w - 0.06, h - 0.06), (0, -0.028, 0.35 + h / 2), M(screen, "glow"), rot=(90, 0, 0), name="tvf_screen")]
    return _place(p, "tv_flat", at, rot)


def smartphone(screen="#cfe8ff", body="#1d2124"):
    """Held prop at origin: phone with the screen facing -Y (toward camera)."""
    return [box((0.085, 0.014, 0.17), (0, 0, -0.085), M(body, "metal", rough=0.35), bevel=0.012, name="phone_body"),
            plane((0.072, 0.15), (0, -0.009, 0), M(screen, "glow"), rot=(90, 0, 0), name="phone_screen")]


def rotary_phone(at, rot=0, color="#c0392b"):
    """90s rotary phone: sloped base, dial disc, handset on top."""
    p = [box((0.24, 0.2, 0.09), (0, 0, 0), M(color, "paint"), bevel=0.03, name="rotary_base"),
         box((0.2, 0.16, 0.07), (0, 0.01, 0.07), M(color, "paint"), bevel=0.03, rot=(-18, 0, 0), name="rotary_top"),
         cyl(0.055, 0.015, (0, -0.075, 0.1), M("#f4ecd8", "paint"), axis="Y", name="rotary_dial"),
         tube([(-0.11, 0, 0.17), (-0.05, 0, 0.21), (0.05, 0, 0.21), (0.11, 0, 0.17)], 0.018,
              M(color, "paint"), name="rotary_handset")]
    for sx in (-1, 1):
        p.append(cyl(0.035, 0.05, (0.11 * sx, 0, 0.13), M(color, "paint"), name="rotary_ear"))
    return _place(p, "rotary_phone", at, rot)


def chat_bubble(at, text="seen", rot=0, w=0.52):
    """Floating chat bubble with a word in it; pop_in() it on the punchline."""
    p = [box((w, 0.05, 0.24), (0, 0, 0), M("#ffffff", "paint"), bevel=0.07, name="bubble_body"),
         cyl(0.001, 0.12, (-w * 0.28, 0, -0.1), M("#ffffff", "paint"), r2=0.045, name="bubble_tail"),
         text3d(text, (0, -0.035, 0.12), size=0.13, mat=M("#3a3f45", "paint"), depth=0.008, name="bubble_text")]
    return _place(p, "chat_bubble", at, rot)


# ---------------------------------------------------------------- furniture
def sofa(at, rot=0, color="#3e6b8a"):
    """Two-seat sofa, front facing -Y. Seat top ~0.48, back top ~0.98."""
    dark = M(color, "fabric")
    p = [box((1.9, 0.85, 0.42), (0, 0, 0.06), dark, bevel=0.06, name="sofa_base"),
         box((1.9, 0.24, 0.62), (0, 0.32, 0.42), dark, bevel=0.06, name="sofa_back")]
    for sx in (-1, 1):
        p.append(box((0.26, 0.85, 0.34), (0.82 * sx, 0, 0.42), dark, bevel=0.07, name="sofa_arm"))
        p.append(box((0.72, 0.6, 0.14), (0.4 * sx, -0.06, 0.44), M(color, "fabric", var=0.12),
                     bevel=0.05, name="sofa_cushion"))
    return _place(p, "sofa", at, rot)


def bed(at, rot=0, blanket="#b84a5a", frame="#6e5238"):
    """Single bed, headboard at +Y, foot toward -Y. Mattress top ~0.58."""
    p = [box((1.15, 2.15, 0.3), (0, 0, 0.08), M(frame, "wood"), bevel=0.03, name="bed_frame"),
         box((1.15, 0.09, 1.05), (0, 1.05, 0), M(frame, "wood"), bevel=0.03, name="bed_headboard"),
         box((1.05, 2.0, 0.22), (0, 0, 0.36), M("#f2ede2", "fabric"), bevel=0.06, name="bed_mattress"),
         box((0.68, 0.42, 0.14), (0, 0.72, 0.56), M("#ffffff", "fabric"), bevel=0.06, name="bed_pillow"),
         box((1.1, 1.35, 0.12), (0, -0.32, 0.52), M(blanket, "fabric"), bevel=0.05, name="bed_blanket")]
    return _place(p, "bed", at, rot)


def porch(at, rot=0, w=4.4, deck="#8a6a4a", post="#f4ecd8"):
    """Front porch: deck 0.45 high, steps down toward -Y, two posts and a roof slab.
    Place its back edge (+Y side) against the house front wall."""
    p = [box((w, 1.5, 0.45), (0, 0, 0), M(deck, "planks", scale=0.5), bevel=0.02, name="porch_deck"),
         box((1.4, 0.32, 0.3), (0, -0.9, 0), M(deck, "planks", scale=0.5), name="porch_step1"),
         box((1.4, 0.32, 0.15), (0, -1.2, 0), M(deck, "planks", scale=0.5), name="porch_step2"),
         box((w + 0.3, 1.8, 0.09), (0, -0.05, 2.62), M("#7a4a3a", "paint"), bevel=0.02,
             rot=(7, 0, 0), name="porch_roof")]
    for sx in (-1, 1):
        p.append(box((0.14, 0.14, 2.2), ((w / 2 - 0.25) * sx, -0.6, 0.45), M(post, "paint"), name="porch_post"))
    return _place(p, "porch", at, rot)


def mailbox_us(at, rot=0, color="#3a5a8a"):
    """Classic US curbside mailbox on a post, red flag up."""
    p = [box((0.09, 0.09, 1.0), (0, 0, 0), M("#6e5238", "wood"), name="mail_post"),
         box((0.26, 0.52, 0.24), (0, 0, 1.0), M(color, "metal", rough=0.4), bevel=0.03, name="mail_box"),
         cyl(0.13, 0.52, (0, 0.26, 1.24), M(color, "metal", rough=0.4), axis="Y", name="mail_top"),
         box((0.03, 0.05, 0.3), (0.15, -0.18, 1.1), M("#c0392b", "paint"), name="mail_flag")]
    return _place(p, "mailbox_us", at, rot)


def wall_clock(at, rot=0, hour=12, minute=0):
    """Round wall clock facing -Y."""
    p = [cyl(0.21, 0.045, (0, 0.02, 0), M("#2b2d33", "paint"), axis="Y", name="clock_rim"),
         cyl(0.185, 0.05, (0, 0.015, 0), M("#ffffff", "paint"), axis="Y", name="clock_face")]
    for ang, ln, wd in ((hour % 12 * 30, 0.1, 0.022), (minute * 6, 0.15, 0.014)):
        a = math.radians(ang)
        p.append(box((wd, 0.012, ln), (math.sin(a) * ln / 2, -0.012, math.cos(a) * ln / 2),
                     M("#222222", "paint"), rot=(0, -ang, 0), name="clock_hand"))
    return _place(p, "wall_clock", at, rot)


# ---------------------------------------------------------------- food & small props
def cereal_bowl(at, r=0.17, rot=0, bowl="#d63a2f"):
    """Bowl of cereal with milk and a spoon. r=0.3 reads bigger than a kid's head."""
    h = r * 0.62
    p = [cyl(r * 0.55, h, (0, 0, 0), M(bowl, "paint"), r2=r, seg=28, name="bowl_body"),
         cyl(r * 0.92, 0.015, (0, 0, h - 0.02), M("#fff6e8", "paint"), seg=28, name="bowl_milk")]
    cols = ("#e8a33d", "#d97b2f", "#f2c14e", "#c95f8a")
    for i in range(16):
        a = i * 2.39996                      # golden-angle scatter, deterministic
        rr = r * 0.78 * math.sqrt((i + 0.5) / 16)
        p.append(ball(r * 0.11, (rr * math.cos(a), rr * math.sin(a), h - 0.005),
                      M(cols[i % 4], "paint"), squash=(1, 1, 0.55), seg=12, name="cereal_bit"))
    p.append(tube([(r * 0.3, r * 0.2, h), (r * 0.75, r * 0.55, h + r * 0.55)], r * 0.045,
                  M("#c8ccd2", "metal", rough=0.25), name="spoon_handle"))
    p.append(ball(r * 0.16, (r * 0.28, r * 0.18, h - 0.01), M("#c8ccd2", "metal", rough=0.25),
                  squash=(1, 1.3, 0.3), seg=14, name="spoon_head"))
    return _place(p, "cereal_bowl", at, rot)


def cereal_box(at, rot=0, label="SUGAR!", color="#f2a03d"):
    """Bright cereal box with a shouty label."""
    p = [box((0.3, 0.07, 0.44), (0, 0, 0), M(color, "paint"), bevel=0.012, name="cerealbox_body"),
         plane((0.26, 0.18), (0, -0.037, 0.3), M("#d63a2f", "paint"), rot=(90, 0, 0), name="cerealbox_band"),
         text3d(label, (0, -0.045, 0.3), size=0.085, mat=M("#ffffff", "paint"), depth=0.006,
                name="cerealbox_text"),
         ball(0.07, (0, -0.04, 0.13), M("#fff6e8", "paint"), squash=(1.4, 0.25, 0.7), seg=16,
              name="cerealbox_bowl")]
    return _place(p, "cereal_box", at, rot)


def camera_film(body="#2b2d33"):
    """Held prop at origin: 90s film camera, lens toward -Y."""
    return [box((0.17, 0.07, 0.105), (0, 0, -0.052), M(body, "paint"), bevel=0.02, name="cam_body"),
            cyl(0.032, 0.045, (0, -0.055, 0), M("#16181b", "metal", rough=0.25), axis="Y", name="cam_lens"),
            cyl(0.02, 0.01, (0, -0.08, 0), M("#7fd4ff", "glow"), axis="Y", name="cam_glass"),
            box((0.05, 0.02, 0.035), (0.055, -0.03, 0.02), M("#fff2c8", "glow"), bevel=0.008, name="cam_flash"),
            ball(0.011, (-0.06, -0.037, 0.032), M("#c0392b", "glow"), seg=10, name="cam_lamp")]


def thumb(skin="#f2c49b"):
    """Held prop at origin: one giant thumb, for the 'half the photos were your thumb' gag."""
    return [cyl(0.075, 0.34, (0, 0, -0.17), M(skin, "paint"), r2=0.068, seg=20, name="thumb_shaft"),
            ball(0.072, (0, 0, 0.17), M(skin, "paint"), squash=(1, 0.92, 1.15), seg=20, name="thumb_tip"),
            ball(0.045, (0, -0.055, 0.2), M("#f7dcc0", "paint"), squash=(0.85, 0.35, 1.1), seg=16,
                 name="thumb_nail")]


def game_controller(body="#2b2d33"):
    """Held prop at origin: game controller."""
    p = [box((0.19, 0.045, 0.11), (0, 0, -0.055), M(body, "paint"), bevel=0.035, name="pad_body")]
    for sx, col in ((-1, "#3a3f45"), (1, "#d63a2f")):
        p.append(cyl(0.016, 0.03, (0.045 * sx, -0.03, 0.005), M(col, "paint"), axis="Y", name="pad_stick"))
    for i, col in enumerate(("#f2c14e", "#3fae5a", "#3a7bd5")):
        p.append(ball(0.011, (0.068 + 0.02 * (i % 2), -0.028, 0.03 - 0.022 * i),
                      M(col, "paint"), seg=10, name="pad_button"))
    return p


def christmas_tree(at, h=2.2, rot=0):
    """Christmas tree with ornaments and a glowing star."""
    p = [cyl(0.09, 0.35, (0, 0, 0), M("#6e4630", "wood"), name="tree_trunk"),
         cyl(0.34, 0.12, (0, 0, 0), M("#8a2f35", "paint"), r2=0.27, seg=20, name="tree_pot")]
    tiers = ((0.62, 0.32), (0.48, 0.95), (0.33, 1.5))
    for r, z in tiers:
        p.append(cyl(r * h / 2.2, h * 0.42, (0, 0, z * h / 2.2), M("#2e6b3e", "paint"),
                     r2=0.02, seg=24, name="tree_tier"))
    cols = ("#d63a2f", "#f2c14e", "#3a7bd5", "#e8e8f0")
    for i in range(22):
        a = i * 2.39996
        t = (i + 0.5) / 22
        z = (0.45 + 1.45 * t) * h / 2.2
        rr = (0.58 - 0.42 * t) * h / 2.2
        p.append(ball(0.035, (rr * math.cos(a), rr * math.sin(a), z), M(cols[i % 4], "glow"),
                      seg=10, name="tree_ornament"))
    p.append(ball(0.07, (0, 0, h * 1.02), M("#ffd94d", "glow"), squash=(1, 0.35, 1.25), seg=12,
                  name="tree_star"))
    return _place(p, "christmas_tree", at, rot)


# ---------------------------------------------------------------- christmas / gag props
def gift_box(at, size=0.5, rot=0, wrap="#c0392b", ribbon="#f2c14e"):
    """Wrapped gift with cross ribbon and a separate lid group (hide/pop it to open).
    Returns (body_group, lid_group)."""
    s = size
    body = [box((s, s * 0.85, s * 0.72), (0, 0, 0), M(wrap, "paint"), bevel=0.02, name="gift_body"),
            box((s * 1.01, s * 0.16, s * 0.73), (0, 0, 0), M(ribbon, "paint"), name="gift_ribbon_a"),
            box((s * 0.16, s * 0.86, s * 0.73), (0, 0, 0), M(ribbon, "paint"), name="gift_ribbon_b")]
    lid = [box((s * 1.08, s * 0.92, s * 0.16), (0, 0, s * 0.72), M(wrap, "paint"), bevel=0.02, name="gift_lid"),
           box((s * 1.09, s * 0.16, s * 0.17), (0, 0, s * 0.72), M(ribbon, "paint"), name="gift_lid_ribbon"),
           ball(s * 0.13, (0, 0, s * 0.92), M(ribbon, "paint"), squash=(1.3, 0.7, 0.55), seg=14, name="gift_bow")]
    return _place(body, "gift_box", at, rot), _place(lid, "gift_lid", at, rot)


def socks(color="#8a8d90"):
    """Held prop at origin: a pair of plain socks, the classic disappointing gift."""
    p = []
    for dx in (-0.055, 0.055):
        p.append(tube([(dx, 0, 0.16), (dx, 0, 0.02), (dx, -0.02, -0.06), (dx, -0.11, -0.08)],
                      0.042, M(color, "fabric"), seg=10, name="sock_leg"))
        p.append(ball(0.045, (dx, -0.12, -0.08), M(color, "fabric"), squash=(0.9, 1.2, 0.8),
                      seg=12, name="sock_toe"))
        p.append(cyl(0.046, 0.035, (dx, 0, 0.145), M("#e8e8e8", "fabric"), seg=12, name="sock_cuff"))
    return p


def toy_rocket():
    """Held prop at origin: bright toy rocket, the gift every kid wants."""
    return [cyl(0.07, 0.3, (0, 0, -0.15), M("#d63a2f", "paint"), r2=0.055, seg=18, name="rocket_body"),
            cyl(0.055, 0.14, (0, 0, 0.15), M("#f2c14e", "paint"), r2=0.001, seg=18, name="rocket_nose"),
            ball(0.032, (0, -0.062, 0.02), M("#8fd8ff", "glow"), seg=12, name="rocket_window"),
            box((0.02, 0.09, 0.13), (-0.085, 0, -0.16), M("#3a7bd5", "paint"), bevel=0.01, name="rocket_fin_l"),
            box((0.02, 0.09, 0.13), (0.085, 0, -0.16), M("#3a7bd5", "paint"), bevel=0.01, name="rocket_fin_r")]


def calendar_page(at, text="DEC 25", rot=0, sub=""):
    """Wall calendar page with a big date (diegetic text, no subtitle needed)."""
    p = [box((0.52, 0.03, 0.66), (0, 0, 0), M("#ffffff", "paint"), bevel=0.01, name="cal_paper"),
         box((0.52, 0.035, 0.14), (0, 0, 0.52), M("#c0392b", "paint"), name="cal_header"),
         text3d(text, (0, -0.03, 0.3), size=0.17, mat=M("#222222", "paint"), depth=0.008, name="cal_text")]
    if sub:
        p.append(text3d(sub, (0, -0.03, 0.1), size=0.07, mat=M("#8a8d90", "paint"), depth=0.008,
                        name="cal_sub"))
    return _place(p, "calendar_page", at, rot)


def fireplace(at, rot=0):
    """Simple fireplace with glowing fire, for warm practical light in frame."""
    p = [box((1.5, 0.42, 1.25), (0, 0, 0), M("#8a5a4a", "brick", scale=0.5), bevel=0.03, name="fp_body"),
         box((1.7, 0.5, 0.09), (0, -0.02, 1.25), M("#6e4630", "wood"), bevel=0.02, name="fp_mantel"),
         box((0.85, 0.3, 0.78), (0, -0.08, 0.06), M("#241612", "paint"), name="fp_opening"),
         ball(0.3, (0, -0.16, 0.3), M("#ff9a3d", "glow"), squash=(1.25, 0.55, 0.95), seg=16, name="fp_fire"),
         ball(0.19, (0.05, -0.18, 0.48), M("#ffd94d", "glow"), squash=(1.1, 0.5, 1.15), seg=14, name="fp_flame"),
         cyl(0.055, 0.62, (0, -0.14, 0.1), M("#4a3220", "wood"), axis="X", name="fp_log")]
    return _place(p, "fireplace", at, rot)
