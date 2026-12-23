# DO / DON'T cutaway, two mistakes in one small ramen shop at night (counter seen from the customer side):
#  A) walking in and sitting down to wait for a menu -> DO: buy the meal ticket at the machine by the door first
#     (money in, press the photo button, the ticket drops into the tray), hand it to the staff, then sit.
#  B) sitting and waiting for a glass of water -> DO: the water is self-service: walk to the water urn on the
#     counter, pour your own, take it back to your seat.
# New set drawn for this Reel: ticket machine with photo buttons, bill slot and ticket tray; wooden counter with a
# lit front lip and panels, red-top stools, kitchen behind (tiled wall, steel pots with steam, plain wooden menu
# tags, a dark-blue kitchen noren), two pendant lamps, a steel water urn with stacked cups. Faceless person.
# Facts: sapporo.travel "How to order with a meal ticket" + japan-guide.com/e/e2040.html (both read 24 Dec 2026).
import math, random
import cutkit as K
from cutkit import W, H, seg, ease, back, lerp, rrect, text, lin, disc, TWO_PI

FLOOR = 1860                    # feet y
CT_Y = 1330                     # counter top surface y
CT_X0 = 440                     # counter starts here (machine is left of it)
MX0, MX1, MY0, MY1 = 50, 370, 640, FLOOR - 10     # ticket machine
STOOLS = (640, 840)
URN_X = 975
TOP = (0.78, 0.33, 0.24); TROUSER = (0.20, 0.22, 0.27); SKIN = (0.95, 0.79, 0.65); HAIR = (0.16, 0.12, 0.10)
Z, ZX, ZY = 1.12, 560, 1900
def zoom(c): c.translate(ZX, ZY); c.scale(Z, Z); c.translate(-ZX, -ZY)
BTN = [(0.93, 0.80, 0.55), (0.98, 0.88, 0.70), (0.80, 0.45, 0.25), (0.95, 0.70, 0.40), (0.90, 0.60, 0.35)]
PRESS_BTN = (1, 2)              # column, row of the button that gets pressed

def btn_xy(col, row): return MX0 + 52 + col * 92, MY0 + 150 + row * 104

def draw_bg(c):
    rnd = random.Random(5)
    c.save(); zoom(c)
    # kitchen back wall: warm tiles
    lin(c, 0, 0, 0, CT_Y, [(0, (0.36, 0.27, 0.20)), (0.35, (0.80, 0.70, 0.56)), (1, (0.88, 0.80, 0.66))]); c.rectangle(0, 0, W, CT_Y); c.fill()
    for y in range(520, CT_Y, 46):
        for x in range(CT_X0 - 40 + (23 if (y // 46) % 2 else 0), W + 60, 92):
            c.set_source_rgba(1, 1, 1, 0.10); c.rectangle(x, y, 88, 42); c.fill()
            c.set_source_rgba(0.35, 0.25, 0.15, 0.10); c.rectangle(x, y + 42, 88, 4); c.fill()
    # ceiling beam + menu tags (plain wooden boards, no words)
    lin(c, 0, 0, 0, 330, [(0, (0.18, 0.12, 0.08)), (1, (0.34, 0.23, 0.14))]); c.rectangle(0, 0, W, 330); c.fill()
    for i, x in enumerate(range(CT_X0 - 10, W - 40, 70)):
        c.set_source_rgba(0, 0, 0, 0.25); rrect(c, x + 5, 344, 56, 170, 4); c.fill()
        lin(c, x, 0, x + 56, 0, [(0, (0.86, 0.74, 0.54)), (1, (0.78, 0.64, 0.44))]); rrect(c, x, 336, 56, 170, 4); c.fill()
        for k in range(3):
            c.set_source_rgba(0.25, 0.15, 0.08, 0.55); c.rectangle(x + 22, 356 + k * 44, 12, 26); c.fill()
        if i % 3 == 0: disc(c, x + 28, 490, 8, (0.78, 0.20, 0.18))
    c.set_source_rgb(0.22, 0.14, 0.08); c.rectangle(0, 326, W, 14); c.fill()
    # kitchen doorway with a dark-blue noren
    c.set_source_rgb(0.15, 0.10, 0.07); c.rectangle(700, 560, 230, 520); c.fill()
    for k in range(3):
        lin(c, 0, 560, 0, 860, [(0, (0.15, 0.22, 0.40)), (1, (0.10, 0.15, 0.30))]); rrect(c, 704 + k * 76, 560, 70, 300, 6); c.fill()
    c.set_source_rgb(0.95, 0.92, 0.86); c.set_line_width(9); c.arc(815, 690, 46, 0, TWO_PI); c.stroke()
    c.set_source_rgb(0.95, 0.92, 0.86); c.rectangle(806, 664, 18, 52); c.fill()
    # shelf with steel pots behind the counter
    c.set_source_rgb(0.40, 0.27, 0.16); c.rectangle(CT_X0, 1110, W - CT_X0, 26); c.fill()
    for px, pw_, ph in ((500, 150, 150), (980, 140, 130)):
        lin(c, px, 0, px + pw_, 0, [(0, (0.55, 0.57, 0.60)), (0.35, (0.92, 0.93, 0.95)), (0.7, (0.70, 0.72, 0.75)), (1, (0.50, 0.52, 0.55))])
        rrect(c, px, 1110 - ph, pw_, ph, 12); c.fill()
        c.set_source_rgb(0.35, 0.36, 0.38); c.rectangle(px - 8, 1110 - ph, pw_ + 16, 12); c.fill()
    # pendant lamps
    for lx in (600, 900):
        c.set_source_rgb(0.12, 0.10, 0.08); c.rectangle(lx - 3, 340, 6, 300); c.fill()
        lin(c, lx - 80, 0, lx + 80, 0, [(0, (0.55, 0.22, 0.15)), (0.5, (0.85, 0.38, 0.25)), (1, (0.50, 0.20, 0.13))])
        c.move_to(lx - 30, 630); c.line_to(lx + 30, 630); c.line_to(lx + 90, 720); c.line_to(lx - 90, 720); c.close_path(); c.fill()
        disc(c, lx, 722, 30, (1, 0.93, 0.70))
        K.glow(c, lx, 760, 520, (1, 0.82, 0.50), 0.32)
    # entrance wall on the left (behind the machine) + a sliver of the night street through the door glass
    lin(c, 0, 0, 0, FLOOR, [(0, (0.30, 0.22, 0.16)), (1, (0.42, 0.31, 0.21))]); c.rectangle(0, 330, CT_X0 - 20, FLOOR - 330); c.fill()
    lin(c, 0, 380, 0, 1500, [(0, (0.10, 0.12, 0.25)), (1, (0.25, 0.22, 0.35))]); c.rectangle(10, 380, 30, 1120); c.fill()
    for _ in range(18): disc(c, rnd.uniform(14, 36), rnd.uniform(400, 1480), rnd.uniform(2, 5), (1, 0.75, 0.4), 0.8)
    # floor: dark stone tiles
    lin(c, 0, 1620, 0, H, [(0, (0.30, 0.27, 0.24)), (1, (0.20, 0.18, 0.16))]); c.rectangle(0, 1620, W, H - 1620); c.fill()
    for x in range(-100, W + 100, 180):
        c.set_source_rgba(0, 0, 0, 0.25); c.move_to(x, 1620); c.line_to(x - 140, H); c.set_line_width(4); c.stroke()
    for y in (1700, 1800, 1910): c.set_source_rgba(0, 0, 0, 0.22); c.rectangle(0, y, W, 4); c.fill()
    for _ in range(500): disc(c, rnd.uniform(0, W), rnd.uniform(1625, H), rnd.uniform(1, 4), rnd.choice([(0.45, 0.42, 0.38), (0.15, 0.13, 0.12)]), 0.35)
    # counter: front panels + lit top lip
    c.set_source_rgba(0, 0, 0, 0.30); c.rectangle(CT_X0 + 10, CT_Y + 30, W - CT_X0, 330); c.fill()
    lin(c, 0, CT_Y, 0, 1650, [(0, (0.50, 0.32, 0.18)), (1, (0.34, 0.21, 0.11))]); c.rectangle(CT_X0, CT_Y, W - CT_X0, 1650 - CT_Y); c.fill()
    for x in range(CT_X0, W, 110):
        c.set_source_rgba(0, 0, 0, 0.20); c.rectangle(x, CT_Y + 50, 5, 1650 - CT_Y - 50); c.fill()
        c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(x + 5, CT_Y + 50, 4, 1650 - CT_Y - 50); c.fill()
    for _ in range(40):
        y = rnd.uniform(CT_Y + 60, 1640); x = rnd.uniform(CT_X0, W); L = rnd.uniform(40, 160)
        c.set_source_rgba(0.25, 0.14, 0.06, 0.18); c.rectangle(x, y, L, 2); c.fill()
    lin(c, 0, CT_Y - 14, 0, CT_Y + 46, [(0, (0.92, 0.74, 0.50)), (1, (0.74, 0.53, 0.32))]); c.rectangle(CT_X0 - 20, CT_Y - 14, W - CT_X0 + 20, 60); c.fill()
    c.set_source_rgba(1, 1, 1, 0.40); c.rectangle(CT_X0 - 20, CT_Y - 14, W - CT_X0 + 20, 5); c.fill()
    c.set_source_rgba(0, 0, 0, 0.25); c.rectangle(CT_X0 - 20, CT_Y + 46, W - CT_X0 + 20, 10); c.fill()
    # condiment tray on the counter (plain pots, no labels)
    for k, col in enumerate(((0.75, 0.18, 0.12), (0.92, 0.88, 0.80), (0.25, 0.18, 0.12))):
        x = 560 + k * 46
        c.set_source_rgba(0, 0, 0, 0.2); rrect(c, x + 4, CT_Y - 74, 36, 64, 10); c.fill()
        lin(c, x, 0, x + 36, 0, [(0, tuple(v * 0.8 for v in col)), (0.4, col), (1, tuple(v * 0.7 for v in col))]); rrect(c, x, CT_Y - 78, 36, 64, 10); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(x + 7, CT_Y - 70, 5, 44); c.fill()
    # chopstick box
    c.set_source_rgba(0, 0, 0, 0.2); rrect(c, 734, CT_Y - 62, 120, 52, 6); c.fill()
    lin(c, 730, 0, 850, 0, [(0, (0.40, 0.24, 0.12)), (1, (0.55, 0.34, 0.18))]); rrect(c, 730, CT_Y - 66, 120, 52, 6); c.fill()
    for k in range(8): c.set_source_rgb(0.92, 0.84, 0.66); c.rectangle(740 + k * 13, CT_Y - 92, 6, 30); c.fill()
    # water urn + stacked cups at the right end of the counter
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, URN_X - 62, CT_Y - 262, 136, 252, 26); c.fill()
    lin(c, URN_X - 70, 0, URN_X + 70, 0, [(0, (0.50, 0.53, 0.56)), (0.3, (0.95, 0.96, 0.97)), (0.6, (0.72, 0.75, 0.78)), (1, (0.45, 0.48, 0.51))])
    rrect(c, URN_X - 66, CT_Y - 270, 132, 256, 24); c.fill()
    c.set_source_rgb(0.30, 0.32, 0.35); rrect(c, URN_X - 72, CT_Y - 286, 144, 24, 10); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.rectangle(URN_X - 40, CT_Y - 250, 10, 200); c.fill()
    c.set_source_rgb(0.25, 0.27, 0.30); rrect(c, URN_X - 100, CT_Y - 120, 40, 22, 8); c.fill()          # tap to the left
    c.set_source_rgb(0.18, 0.40, 0.70); rrect(c, URN_X - 96, CT_Y - 136, 16, 18, 4); c.fill()           # blue tap knob
    for k in range(4):                                                                                    # stacked cups
        cx_, cy_ = 870, CT_Y - 14 - k * 18
        c.set_source_rgba(0.80, 0.90, 0.96, 0.75); c.move_to(cx_ - 26, cy_ - 50); c.line_to(cx_ + 26, cy_ - 50); c.line_to(cx_ + 20, cy_); c.line_to(cx_ - 20, cy_); c.close_path(); c.fill()
        c.set_source_rgba(1, 1, 1, 0.6); c.rectangle(cx_ - 18, cy_ - 46, 5, 40); c.fill()
    # stools
    for sx in STOOLS:
        c.set_source_rgba(0, 0, 0, 0.30); c.save(); c.translate(sx, FLOOR); c.scale(1, 0.22); c.arc(0, 0, 90, 0, TWO_PI); c.restore(); c.fill()
        c.set_source_rgb(0.20, 0.20, 0.22); c.rectangle(sx - 10, 1660, 20, FLOOR - 1660); c.fill()
        c.set_source_rgb(0.35, 0.35, 0.38); c.save(); c.translate(sx, FLOOR - 6); c.scale(1, 0.25); c.arc(0, 0, 70, 0, TWO_PI); c.restore(); c.fill()
        lin(c, 0, 1630, 0, 1680, [(0, (0.86, 0.22, 0.18)), (1, (0.60, 0.12, 0.10))]); rrect(c, sx - 80, 1630, 160, 46, 22); c.fill()
        c.set_source_rgba(1, 1, 1, 0.30); rrect(c, sx - 60, 1636, 90, 10, 5); c.fill()
    # ticket machine (front view), standing on the floor by the entrance
    c.set_source_rgba(0, 0, 0, 0.30); rrect(c, MX0 + 14, MY0 + 22, MX1 - MX0, MY1 - MY0, 22); c.fill()
    lin(c, MX0, 0, MX1, 0, [(0, (0.80, 0.80, 0.78)), (0.25, (0.97, 0.96, 0.93)), (1, (0.78, 0.78, 0.75))]); rrect(c, MX0, MY0, MX1 - MX0, MY1 - MY0, 22); c.fill()
    lin(c, 0, MY0, 0, MY0 + 90, [(0, (0.85, 0.20, 0.16)), (1, (0.65, 0.12, 0.10))]); rrect(c, MX0, MY0, MX1 - MX0, 90, 22); c.fill()
    c.set_source_rgb(0.98, 0.95, 0.88); c.arc(MX0 + 70, MY0 + 46, 24, 0, TWO_PI); c.fill()                  # bowl pictogram on the header
    c.set_source_rgb(0.85, 0.20, 0.16); c.rectangle(MX0 + 44, MY0 + 22, 52, 22); c.fill()
    for k in range(3): c.set_source_rgba(0.98, 0.95, 0.88, 0.9); rrect(c, MX0 + 120 + k * 60, MY0 + 36, 44, 16, 6); c.fill()
    c.set_source_rgb(0.14, 0.15, 0.18); rrect(c, MX0 + 24, MY0 + 112, MX1 - MX0 - 48, 560, 14); c.fill()  # button panel
    for col in range(3):
        for row in range(5):
            bx, by = btn_xy(col, row)
            c.set_source_rgb(0.96, 0.94, 0.90); rrect(c, bx - 6, by - 6, 84, 92, 8); c.fill()
            lin(c, 0, by, 0, by + 56, [(0, (0.30, 0.22, 0.16)), (1, (0.18, 0.12, 0.08))]); rrect(c, bx, by, 72, 56, 6); c.fill()
            bc = BTN[(col + row * 2) % len(BTN)]
            disc(c, bx + 36, by + 32, 22, (0.95, 0.95, 0.93)); disc(c, bx + 36, by + 30, 17, bc)               # a bowl photo
            disc(c, bx + 30, by + 26, 5, (1, 0.85, 0.3)); disc(c, bx + 44, by + 28, 5, (0.4, 0.65, 0.3))
            c.set_source_rgb(0.20, 0.55, 0.30); rrect(c, bx + 10, by + 64, 52, 14, 5); c.fill()               # price lamp
    c.set_source_rgb(0.20, 0.20, 0.22); rrect(c, MX1 - 120, MY0 + 700, 86, 26, 8); c.fill()               # bill slot
    c.set_source_rgb(0.05, 0.05, 0.06); c.rectangle(MX1 - 110, MY0 + 710, 66, 6); c.fill()
    c.set_source_rgb(0.20, 0.20, 0.22); rrect(c, MX0 + 40, MY0 + 700, 50, 26, 8); c.fill()                 # coin slot
    c.set_source_rgb(0.05, 0.05, 0.06); c.rectangle(MX0 + 60, MY0 + 706, 10, 14); c.fill()
    lin(c, 0, MY0 + 800, 0, MY0 + 900, [(0, (0.10, 0.10, 0.12)), (1, (0.30, 0.30, 0.33))]); rrect(c, MX0 + 60, MY0 + 800, MX1 - MX0 - 120, 96, 14); c.fill()  # ticket tray
    c.set_source_rgba(1, 1, 1, 0.25); rrect(c, MX0 + 60, MY0 + 800, MX1 - MX0 - 120, 8, 4); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.rectangle(MX0 + 18, MY0 + 120, 8, 560); c.fill()                     # side sheen
    K.glow(c, (MX0 + MX1) / 2, MY0 + 400, 380, (0.80, 0.90, 1.0), 0.18)
    c.restore()
    K.vignette(c, 0.42)

# ---------- actors ----------
def person(c, x, y, dirn=1, walk=None, arm=None):
    """Faceless person in side view, feet at y. arm = (tx, ty) for the front hand to reach to, else swinging."""
    st = 0 if walk is None else math.sin(walk)
    for k, sgn in ((0, 1), (1, -1)):
        fx = x + dirn * 34 * st * sgn
        fy = y - (max(0, math.sin(walk + k * math.pi)) * 26 if walk is not None else 0)
        hip = (x + dirn * 6 * sgn, y - 300)
        c.set_source_rgb(*TROUSER); c.set_line_width(46); c.set_line_cap(1); c.move_to(*hip); c.line_to(fx, fy - 30); c.stroke(); c.set_line_cap(0)
        c.save(); c.translate(fx, fy); c.scale(dirn, 1)
        c.set_source_rgba(0, 0, 0, 0.2); c.save(); c.scale(1, 0.25); c.arc(8, 20, 46, 0, TWO_PI); c.restore(); c.fill()
        c.set_source_rgb(0.15, 0.15, 0.17); rrect(c, -30, -34, 84, 36, 14); c.fill(); c.set_source_rgba(1, 1, 1, 0.2); rrect(c, -20, -30, 50, 6, 3); c.fill()
        c.restore()
    by = y - 300
    sw = 0 if walk is None else math.sin(walk + math.pi) * 0.35
    sx, sy = x - dirn * 60, by - 300                       # back arm (behind the body)
    c.save(); c.translate(sx, sy); c.rotate(-sw * dirn); c.set_source_rgb(*tuple(v * 0.62 for v in TOP)); rrect(c, -22, 0, 44, 250, 22); c.fill()
    c.set_source_rgb(SKIN[0] - 0.06, SKIN[1] - 0.08, SKIN[2] - 0.08); c.arc(0, 262, 22, 0, TWO_PI); c.fill(); c.restore()
    lin(c, x - 90, 0, x + 90, 0, [(0, tuple(v * 0.8 for v in TOP)), (0.5, TOP), (1, tuple(v * 0.72 for v in TOP))]); rrect(c, x - 88, by - 330, 176, 350, 60); c.fill()
    c.set_source_rgba(1, 1, 1, 0.10); rrect(c, x - 70, by - 320, 30, 300, 14); c.fill()
    fx_, fy_ = x + dirn * 60, by - 300                     # front arm
    if arm:
        tx, ty = arm; ang = math.atan2(ty - fy_, tx - fx_); L = min(300, math.hypot(tx - fx_, ty - fy_))
        c.save(); c.translate(fx_, fy_); c.rotate(ang - math.pi / 2)
        c.set_source_rgb(*tuple(v * 0.88 for v in TOP)); rrect(c, -22, 0, 44, L - 10, 22); c.fill()
        c.set_source_rgb(*SKIN); c.arc(0, L, 24, 0, TWO_PI); c.fill(); c.restore()
    else:
        c.save(); c.translate(fx_, fy_); c.rotate(sw * dirn); c.set_source_rgb(*tuple(v * 0.88 for v in TOP)); rrect(c, -22, 0, 44, 250, 22); c.fill()
        c.set_source_rgb(*SKIN); c.arc(0, 262, 22, 0, TWO_PI); c.fill(); c.restore()
    hy = by - 400
    c.set_source_rgb(*SKIN); c.arc(x, hy, 72, 0, TWO_PI); c.fill()
    c.set_source_rgb(*HAIR); c.arc(x - dirn * 8, hy - 16, 74, math.pi, TWO_PI); c.fill(); c.arc(x - dirn * 40, hy - 10, 50, 0, TWO_PI); c.fill()
    c.set_source_rgb(SKIN[0] - 0.05, SKIN[1] - 0.08, SKIN[2] - 0.08); c.arc(x - dirn * 10, hy + 6, 16, 0, TWO_PI); c.fill()

def seated(c, x, sink=1.0, hands_up=0.0, bob=0.0):
    """Seen from behind on a stool at x: back, head of hair, elbows on the counter. sink 0..1 eases into the seat."""
    base = 1636 + 30 * (1 - sink) + bob
    c.set_source_rgba(0, 0, 0, 0.18); rrect(c, x - 96, base - 340, 196, 350, 60); c.fill()
    lin(c, x - 95, 0, x + 95, 0, [(0, tuple(v * 0.72 for v in TOP)), (0.5, TOP), (1, tuple(v * 0.70 for v in TOP))]); rrect(c, x - 92, base - 350, 184, 356, 64); c.fill()
    c.set_source_rgba(0, 0, 0, 0.10); c.rectangle(x - 4, base - 330, 8, 320); c.fill()
    for side in (-1, 1):                                   # upper arms going forward to the counter
        c.set_source_rgb(*tuple(v * 0.82 for v in TOP)); rrect(c, x + side * 78 - 24, base - 330 - 20 * hands_up, 48, 190, 24); c.fill()
    c.set_source_rgb(SKIN[0] - 0.08, SKIN[1] - 0.10, SKIN[2] - 0.10); rrect(c, x - 30, base - 380, 60, 50, 20); c.fill()  # neck
    c.set_source_rgb(*HAIR); c.arc(x, base - 440, 76, 0, TWO_PI); c.fill()
    c.set_source_rgba(1, 1, 1, 0.10); c.arc(x - 24, base - 470, 30, 0, TWO_PI); c.fill()
    for side in (-1, 1): c.set_source_rgb(*SKIN); c.arc(x + side * 74, base - 440, 16, 0, TWO_PI); c.fill()        # ears

def dots(c, t, x, y):
    for k in range(3):
        a = 0.3 + 0.7 * max(0, math.sin(t * 5 - k * 0.9))
        disc(c, x - 50 + k * 50, y - 12 * max(0, math.sin(t * 5 - k * 0.9)), 14, K.CREAM, a)

def ticket(c, x, y, ang=0.0, s=1.45):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0, 0, 0, 0.25); rrect(c, -40, -20, 86, 48, 4); c.fill()
    c.set_source_rgb(0.99, 0.98, 0.94); rrect(c, -44, -26, 86, 48, 4); c.fill()
    c.set_source_rgb(0.85, 0.20, 0.16); c.rectangle(-44, -26, 18, 48); c.fill()
    for k in range(3): c.set_source_rgba(0.2, 0.2, 0.2, 0.6); c.rectangle(-16, -14 + k * 12, 44 - k * 10, 5); c.fill()
    c.restore()

def bill(c, x, y, a=1.0, sq=1.0):
    c.save(); c.translate(x, y); c.scale(1, sq)
    c.set_source_rgba(0.55, 0.62, 0.48, a); rrect(c, -50, -26, 100, 52, 5); c.fill()
    c.set_source_rgba(0.85, 0.88, 0.78, a); c.arc(18, 0, 15, 0, TWO_PI); c.fill()
    c.set_source_rgba(0.35, 0.42, 0.30, a); c.rectangle(-40, -16, 34, 6); c.fill(); c.rectangle(-40, 8, 24, 6); c.fill()
    c.restore()

def cup(c, x, y, fill=0.0):
    c.save(); c.translate(x, y); c.scale(1.35, 1.35); c.translate(-x, -y); _cup(c, x, y, fill); c.restore()

def _cup(c, x, y, fill=0.0):
    c.set_source_rgba(0, 0, 0, 0.2); c.save(); c.translate(x, y + 4); c.scale(1, 0.25); c.arc(0, 0, 26, 0, TWO_PI); c.restore(); c.fill()
    c.set_source_rgba(0.80, 0.90, 0.96, 0.75); c.move_to(x - 26, y - 56); c.line_to(x + 26, y - 56); c.line_to(x + 20, y); c.line_to(x - 20, y); c.close_path(); c.fill()
    if fill > 0:
        h = 50 * fill; c.set_source_rgba(0.45, 0.70, 0.95, 0.85); c.move_to(x - 20 - 6 * fill, y - h); c.line_to(x + 20 + 6 * fill, y - h); c.line_to(x + 20, y); c.line_to(x - 20, y); c.close_path(); c.fill()
    c.set_source_rgba(1, 1, 1, 0.7); c.rectangle(x - 18, y - 50, 5, 44); c.fill()

def bowl(c, t, x, y, a=1.0):
    c.set_source_rgba(0, 0, 0, 0.25 * a); c.save(); c.translate(x, y + 6); c.scale(1, 0.22); c.arc(0, 0, 110, 0, TWO_PI); c.restore(); c.fill()
    c.save(); c.translate(x, y)
    lin(c, -100, 0, 100, 0, [(0, (0.55, 0.10, 0.08)), (0.4, (0.85, 0.22, 0.16)), (1, (0.50, 0.08, 0.06))])
    c.move_to(-110, -70); c.curve_to(-100, 10, 100, 10, 110, -70); c.close_path(); c.fill()
    c.set_source_rgba(0.96, 0.85, 0.60, a); c.save(); c.translate(0, -70); c.scale(1, 0.22); c.arc(0, 0, 108, 0, TWO_PI); c.restore(); c.fill()
    disc(c, -30, -74, 18, (1, 0.97, 0.9), a); disc(c, -30, -74, 9, (1, 0.72, 0.15), a)              # egg
    c.set_source_rgba(0.55, 0.32, 0.20, a); rrect(c, 10, -86, 54, 22, 8); c.fill()                     # pork
    c.set_source_rgba(0.30, 0.60, 0.25, a); c.rectangle(-70, -80, 26, 8); c.fill()
    c.restore()
    K.steam(c, t, x - 70, y - 90, 3, 70)

def staff_hand(c, x, y, a=1.0):
    """The cook's arm reaching over the counter from the kitchen side (white sleeve)."""
    c.save(); c.rectangle(0, 0, W, CT_Y - 10); c.clip()
    c.translate(x, y); c.scale(0.42, 0.42); K.hand(c, 0, 0, math.pi * 0.85, sleeve=(0.96, 0.95, 0.92)); c.restore()

# ---------- the scene ----------
def scene(c, t):
    c.save(); zoom(c)
    px, py = btn_xy(*PRESS_BTN)
    if t < 10.0:                          # ---------- PART A: ticket first
        if t < 5.2:
            if t < 3.4: K.pulse(c, t, 0.0, 1.6, MX0 - 10, MY0 - 10, MX1 - MX0 + 20, MY1 - MY0 + 20, 30, K.GREEN)
            # 0-1.6 walks in past the machine · 1.6-2.4 sits · 2.4-3.4 waits (dots) · DON'T 3.4 · machine pulses red
            if t < 1.7:
                x = lerp(-120, STOOLS[0], ease(seg(t, 0.0, 1.6))); person(c, x, FLOOR, 1, t * 9)
            else:
                seated(c, STOOLS[0], ease(seg(t, 1.7, 2.2)))
                if t > 2.3: dots(c, t, STOOLS[0], 1080)
            if t >= 3.4: K.pulse(c, t, 3.4, 5.2, MX0 - 10, MY0 - 10, MX1 - MX0 + 20, MY1 - MY0 + 20, 30, K.RED)
        else:
            # after the rewind: standing at the machine. money in 5.6-6.2 · press 6.4-6.8 · ticket drops 7.0-7.6 ·
            # takes it 7.8 · walks to the counter 8.0-8.6 · cook takes it 8.6-9.0 · sits 9.0-9.4 · ring + bowl
            stx = MX1 + 70
            tray_y = MY0 + 860
            if t < 8.0:
                arm = None
                if 5.5 <= t < 6.3:
                    k = ease(seg(t, 5.5, 5.9)); arm = (lerp(stx + 40, MX1 - 77, k), lerp(FLOOR - 560, MY0 + 712, k))
                    if t < 6.2: bill(c, arm[0] - 10, arm[1] + 4, 1, lerp(1, 0.2, seg(t, 5.9, 6.2)))
                elif 6.3 <= t < 7.0:
                    k = ease(seg(t, 6.3, 6.55)); push = math.sin(math.pi * seg(t, 6.55, 6.85)) * 10
                    arm = (lerp(stx + 40, px + 36 + push, k), lerp(FLOOR - 560, py + 30, k))
                elif 7.6 <= t < 8.0:
                    k = ease(seg(t, 7.6, 7.85)); arm = (lerp(stx + 40, (MX0 + MX1) / 2 + 40, k), lerp(FLOOR - 560, tray_y - 10, k))
                # pressed button lights up
                if t >= 6.6:
                    g = 1 if t < 7.6 else max(0, 1 - seg(t, 7.6, 8.0))
                    c.set_source_rgba(1, 0.9, 0.3, 0.55 * g); rrect(c, px - 10, py - 10, 92, 100, 10); c.fill()
                    if t < 7.2: K.ring(c, t, 6.6, px + 36, py + 30, (1, 0.85, 0.2), 0.6)
                # ticket drops into the tray with a bounce
                if 7.0 <= t < 7.85:
                    k = seg(t, 7.0, 7.5); yy = lerp(MY0 + 800, tray_y, back(k)) if k < 1 else tray_y
                    ticket(c, (MX0 + MX1) / 2, yy, 0.1 * math.sin(t * 20) * (1 - k))
                person(c, stx, FLOOR, -1, None, arm)
                if t >= 7.85: ticket(c, (MX0 + MX1) / 2 + 40 + lerp(0, 90, seg(t, 7.85, 8.0)), tray_y - 10 - 60 * seg(t, 7.85, 8.0), 0.3)
            elif t < 9.0:
                x = lerp(stx, STOOLS[0] - 10, ease(seg(t, 8.0, 8.6)))
                hold = (x + 60 + 200 * seg(t, 8.5, 8.7), FLOOR - 640 - 160 * seg(t, 8.5, 8.7))
                taken = t >= 8.75
                if not taken:
                    person(c, x, FLOOR, 1, t * 9 if t < 8.6 else None, hold); ticket(c, hold[0] + 20, hold[1], -0.2)
                else:
                    person(c, x, FLOOR, 1, None)
                if t > 8.45:
                    k = ease(seg(t, 8.45, 8.75)); back_ = ease(seg(t, 8.8, 9.0))
                    hx, hy = 900, lerp(1060, 1210, k) - 220 * back_
                    if taken: ticket(c, hx, hy + 20, 0.4)
                    staff_hand(c, hx, hy)
            else:
                if t > 9.3:
                    sl = ease(seg(t, 9.3, 9.7)); bowl(c, t, lerp(980, 760, sl), CT_Y - 4, 1)
                seated(c, STOOLS[0], ease(seg(t, 9.0, 9.3)))
                if t > 9.5: K.ring(c, t, 9.5, STOOLS[0], 1400)
    else:                                 # ---------- PART B: the water
        if t < 11.4:
            bowl(c, t, 760, CT_Y - 4)
            seated(c, STOOLS[0], 1.0)
            dots(c, t, STOOLS[0], 1080)
            if t >= 10.8: K.pulse(c, t, 10.8, 11.4, URN_X - 110, CT_Y - 300, 200, 300, 30, K.RED)
        else:
            bowl(c, t, 760, CT_Y - 4)
            K.pulse(c, t, 11.5, 12.9, URN_X - 110, CT_Y - 300, 200, 300, 30, K.GREEN)
            stand_x = URN_X - 230
            if t < 11.8:
                seated(c, STOOLS[0], 1 - ease(seg(t, 11.5, 11.8)))
            elif t < 12.8:
                person(c, lerp(STOOLS[0], stand_x, ease(seg(t, 11.8, 12.8))), FLOOR, 1, t * 9)
                cup(c, 870, CT_Y - 68)
            elif t < 14.4:
                tapx, tapy = URN_X - 80, CT_Y - 98
                if t < 13.1:
                    k = ease(seg(t, 12.8, 13.1)); hand_ = (lerp(870, tapx, k), lerp(CT_Y - 40, tapy + 90, k))
                else:
                    hand_ = (tapx, tapy + 90)
                f = seg(t, 13.2, 14.1)
                if 13.15 < t < 14.15:
                    c.set_source_rgba(0.55, 0.78, 1.0, 0.95); c.rectangle(tapx - 7, tapy + 4, 14, 70 - 40 * f); c.fill()
                    disc(c, tapx + math.sin(t * 30) * 4, tapy + 40 + (t * 400) % 40, 5, (0.8, 0.92, 1.0), 0.8)
                person(c, stand_x, FLOOR, 1, None, (hand_[0], hand_[1] + 20))
                cup(c, hand_[0], hand_[1] + 46, f)
            else:
                k = ease(seg(t, 14.4, 15.2)); x = lerp(stand_x, STOOLS[0], k)
                if t < 15.2:
                    hand_ = (x + 150, FLOOR - 640); person(c, x, FLOOR, -1, t * 9, hand_); cup(c, hand_[0], hand_[1] + 46, 1.0)
                else:
                    cup(c, STOOLS[0] + 60, CT_Y - 4, 1.0)
                    seated(c, STOOLS[0], ease(seg(t, 15.2, 15.5)))
                    if t > 15.5: K.ring(c, t, 15.5, STOOLS[0] + 60, CT_Y - 40)
    c.restore()
    for s0 in (5.2, 11.4):
        if s0 - 0.15 <= t < s0 + 0.15: c.set_source_rgba(1, 1, 1, 0.85 * (1 - abs((t - s0) / 0.15))); c.paint()
    if 3.4 <= t < 5.2: K.stamp(c, t, "DON'T", K.RED, 3.4, y=880)
    if 5.4 <= t < 10.0: K.stamp(c, t, "DO THIS", K.GREEN, 5.4, y=880)
    if 10.8 <= t < 11.4: K.stamp(c, t, "DON'T", K.RED, 10.8, y=880)
    if t >= 11.6: K.stamp(c, t, "DO THIS", K.GREEN, 11.6, y=880)
    K.card(c, t, ["Sit and wait", "for a menu?"], 2.0, 3.3, 420)
    K.card(c, t, ["Ticket first,", "then sit."], 5.8, 9.8, 420)
    K.card(c, t, ["Waiting for", "water?"], 10.1, 11.3, 420)
    K.card(c, t, ["Pour your own."], 11.8, 15.8, 420)

K.run(scene, draw_bg, stamps=(3.4, 5.4, 10.8, 11.6), dur=16.0, stills=[0.8, 2.8, 3.9, 6.0, 6.8, 7.4, 8.7, 9.7, 10.9, 12.3, 13.6, 14.8])
