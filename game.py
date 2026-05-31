"""
3D BOX WORLD - pygame only
WASD: di chuyển nhân vật
Chuột: xoay góc nhìn
SPACE: nhảy  SHIFT: chạy  ESC: thoát
"""
import pygame, math, sys

W, H   = 1280, 720
FOV    = math.radians(80)
FOCAL  = (W/2) / math.tan(FOV/2)
NEAR   = 0.3

pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("3D BOX WORLD")
pygame.mouse.set_visible(False)
pygame.event.set_grab(True)
clock  = pygame.font.SysFont("consolas", 15)
clock  = pygame.time.Clock()
font   = pygame.font.SysFont("consolas", 15)

# ── màu ─────────────────────────────────────────────────────────────────────
SKY    = (100, 180, 255)   # xanh trời
WHITE  = (255, 255, 255)   # đường kẻ trắng
BLACK  = (0,   0,   0)

# ── player ──────────────────────────────────────────────────────────────────
px, py, pz  = 0.0, 1.7, 0.0
yaw         = 0.0   # xoay ngang  (chuột X)
pitch       = 0.0   # xoay dọc   (chuột Y)
vy          = 0.0
on_ground   = True

# ── projection ──────────────────────────────────────────────────────────────
def proj(wx, wy, wz):
    dx, dy, dz = wx-px, wy-py, wz-pz
    # yaw
    cy, sy = math.cos(-yaw), math.sin(-yaw)
    x1 =  dx*cy + dz*sy
    z1 = -dx*sy + dz*cy
    y1 =  dy
    # pitch
    cp, sp = math.cos(-pitch), math.sin(-pitch)
    y2 =  y1*cp - z1*sp
    z2 =  y1*sp + z1*cp
    x2 =  x1
    if z2 < NEAR: return None
    sx = int(W/2 + FOCAL*x2/z2)
    sy = int(H/2 - FOCAL*y2/z2)
    return sx, sy, z2

def line3(ax,ay,az, bx,by,bz, col=WHITE, w=1):
    a = proj(ax,ay,az)
    b = proj(bx,by,bz)
    if a and b:
        pygame.draw.line(screen, col, a[:2], b[:2], w)

def box_wire(cx,cy,cz, sx,sy,sz, col=WHITE, w=1):
    hx,hy,hz = sx/2, sy/2, sz/2
    vs = [(cx+dx*hx, cy+dy*hy, cz+dz*hz)
          for dx in(-1,1) for dy in(-1,1) for dz in(-1,1)]
    pv = [proj(*v) for v in vs]
    for a,b in [(0,1),(2,3),(4,5),(6,7),(0,2),(1,3),(4,6),(5,7),(0,4),(1,5),(2,6),(3,7)]:
        if pv[a] and pv[b]:
            pygame.draw.line(screen, col, pv[a][:2], pv[b][:2], w)

def circle3(cx,cy,cz, r, slices=12, col=WHITE, w=1):
    pts = [proj(cx+r*math.cos(2*math.pi*i/slices), cy,
                cz+r*math.sin(2*math.pi*i/slices)) for i in range(slices+1)]
    for i in range(len(pts)-1):
        if pts[i] and pts[i+1]:
            pygame.draw.line(screen, col, pts[i][:2], pts[i+1][:2], w)

# ── hộp lớn (room) ──────────────────────────────────────────────────────────
ROOM  = 30.0   # kích thước phòng
FLOOR =  0.0
CEIL  =  8.0

def draw_room():
    h = ROOM/2
    # Sàn - lưới
    STEP = 3
    for i in range(-int(h), int(h)+STEP, STEP):
        line3(-h, FLOOR, i,   h, FLOOR, i,   WHITE)
        line3( i, FLOOR,-h,   i, FLOOR, h,   WHITE)
    # Trần - lưới
    for i in range(-int(h), int(h)+STEP, STEP):
        line3(-h, CEIL, i,   h, CEIL, i,   WHITE)
        line3( i, CEIL,-h,   i, CEIL, h,   WHITE)
    # 4 cột góc
    for dx,dz in [(-h,-h),(-h,h),(h,-h),(h,h)]:
        line3(dx, FLOOR, dz,  dx, CEIL, dz,  WHITE, 2)
    # Cạnh viền tường
    for dx,dz in [(-h,-h),(-h,h),(h,-h),(h,h)]:
        pass
    # 4 tường – chỉ vẽ khung viền + đường chéo
    walls = [
        ((-h,FLOOR,-h),(-h,FLOOR,h),(-h,CEIL,h),(-h,CEIL,-h)),
        (( h,FLOOR,-h),( h,FLOOR,h),( h,CEIL,h),( h,CEIL,-h)),
        ((-h,FLOOR,-h),( h,FLOOR,-h),( h,CEIL,-h),(-h,CEIL,-h)),
        ((-h,FLOOR, h),( h,FLOOR, h),( h,CEIL, h),(-h,CEIL, h)),
    ]
    for (a,b,c,d) in walls:
        for p1,p2 in [(a,b),(b,c),(c,d),(d,a),(a,c),(b,d)]:
            line3(*p1,*p2, WHITE)

# ── vật thể trong phòng ──────────────────────────────────────────────────────
import random; random.seed(7)
BOXES  = [(random.uniform(-12,12), FLOOR, random.uniform(-12,12),
           random.uniform(1,3), random.uniform(1,4), random.uniform(1,3))
          for _ in range(12)]

PILLARS = [(-8,FLOOR,-8),(-8,FLOOR,8),(8,FLOOR,-8),(8,FLOOR,8)]

def draw_objects():
    # trụ cột
    for (bx,by,bz) in PILLARS:
        box_wire(bx, by+CEIL/2, bz, 1.0, CEIL, 1.0, WHITE, 2)
    # hộp ngẫu nhiên
    dists = sorted(BOXES, key=lambda b: -math.hypot(b[0]-px, b[2]-pz))
    for (bx,by,bz,sx,sy,sz) in dists:
        d = math.hypot(bx-px, bz-pz)
        if d > 45: continue
        box_wire(bx, by+sy/2, bz, sx, sy, sz, WHITE)
    # vòng tròn ở giữa sàn
    circle3(0, FLOOR+0.01, 0, 6, slices=24, col=WHITE)
    circle3(0, FLOOR+0.01, 0, 3, slices=16, col=WHITE)
    # thập giá trên sàn
    line3(-6, FLOOR+0.01, 0,  6, FLOOR+0.01, 0,  WHITE)
    line3( 0, FLOOR+0.01,-6,  0, FLOOR+0.01, 6,  WHITE)

# ── HUD ──────────────────────────────────────────────────────────────────────
def hud(fps, run):
    txts = [f"FPS {fps}", "WASD: di chuyen", "Chuot: goc nhin",
            "SPACE: nhay  SHIFT: chay", "ESC: thoat"]
    for i,t in enumerate(txts):
        screen.blit(font.render(t, True, WHITE), (10, 10+i*18))
    # crosshair
    pygame.draw.line(screen, WHITE, (W//2-10,H//2),(W//2+10,H//2), 1)
    pygame.draw.line(screen, WHITE, (W//2,H//2-10),(W//2,H//2+10), 1)

# ════════════════════════════════════════════════════════════════════════════
MOUSE_SENS = 0.002
PITCH_LIM  = math.radians(85)

while True:
    dt = min(clock.tick(60)/1000, 0.05)

    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            pygame.quit(); sys.exit()
        if e.type == pygame.MOUSEMOTION:
            dx, dy = e.rel
            yaw   += dx * MOUSE_SENS
            pitch += dy * MOUSE_SENS
            pitch  = max(-PITCH_LIM, min(PITCH_LIM, pitch))

    keys = pygame.key.get_pressed()
    run  = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
    spd  = 10.0 if run else 5.0

    # di chuyển theo hướng nhìn ngang (bỏ qua pitch)
    if keys[pygame.K_w]:
        px += math.sin(yaw)*spd*dt
        pz -= math.cos(yaw)*spd*dt
    if keys[pygame.K_s]:
        px -= math.sin(yaw)*spd*dt
        pz += math.cos(yaw)*spd*dt
    if keys[pygame.K_a]:
        px -= math.cos(yaw)*spd*dt
        pz -= math.sin(yaw)*spd*dt
    if keys[pygame.K_d]:
        px += math.cos(yaw)*spd*dt
        pz += math.sin(yaw)*spd*dt

    # giới hạn trong phòng
    lim = ROOM/2 - 0.5
    px = max(-lim, min(lim, px))
    pz = max(-lim, min(lim, pz))

    # nhảy + trọng lực
    if keys[pygame.K_SPACE] and on_ground:
        vy = 8.0; on_ground = False
    vy -= 20*dt; py += vy*dt
    if py <= FLOOR + 1.7:
        py = FLOOR + 1.7; vy = 0; on_ground = True

    # ── render ────────────────────────────────────────────────────────────
    screen.fill(SKY)
    draw_room()
    draw_objects()
    hud(int(clock.get_fps()), run)
    pygame.display.flip()
