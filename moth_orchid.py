# Moth Orchid
# Made by Belyabdelilah

from __future__ import annotations

import argparse
import math
import os
from pathlib import Path

import numpy as np
import pygame


WIDTH, HEIGHT = 1080, 1920
VIDEO_SCALE = 4 / 3
FPS = 30
VIDEO_FOLDER = "video"
INTRO_SECONDS = 4.5
LOOP_SECONDS = 12.0
BACKGROUND = (3, 2, 5)
SEED = 37
VIEW_WIDTH = 1.0

STEM_TIMES = (0.0, 1.5)
LEAF_TIMES = (0.4, 1.6)
ROOT_TIMES = (0.2, 1.4)
FIBER_TIMES = ((0.0, 1.2), (0.9, 1.7))
SMOKE_TIMES = (0.3, 1.2, 1.0)
SPARKLE_TIMES = (2.8, 3.8)
FILL_HEAD = 1.4

# Arching main Phalaenopsis flower spike (cubic Bezier control points in screen coords)
SPIKE_POINTS = ((0.58, 1.76), (0.68, 1.18), (0.56, 0.62), (0.22, 0.36))
SPIKE_DEPTH = -0.02

# Phalaenopsis blooms arranged acropetally (bottom-to-top) along the arching spike:
# (u_along_spike, offset_xy, z_offset, axis, size, spin_deg, (t0, t1))
ORCHIDS = (
    (0.30, (-0.11, -0.01), 0.06, (-0.30, 0.14, 0.94), 0.24, -10.0, (1.0, 2.6)),
    (0.49, (0.12, -0.02), 0.05, (0.28, 0.18, 0.94), 0.23, 12.0, (1.4, 3.0)),
    (0.68, (-0.11, -0.02), 0.04, (-0.24, 0.22, 0.94), 0.21, -8.0, (1.8, 3.4)),
    (0.84, (0.09, -0.03), 0.03, (0.18, 0.26, 0.94), 0.19, 10.0, (2.2, 3.8)),
)

# Unopened / swelling orchid buds near the arching tip
BUDS = (
    (0.94, (-0.03, -0.02), 0.02, (-0.50, 0.35, 0.79), 0.095, 0.048, (2.4, 3.8)),
    (1.00, (-0.02, -0.01), 0.01, (-0.68, 0.22, 0.70), 0.070, 0.036, (2.6, 4.0)),
)

# Broad, fleshy Phalaenopsis basal rosette leaves
LEAVES = (
    (((0.56, 1.76), (0.72, 1.66), (0.86, 1.59), (0.97, 1.56)), 0.090, 22.0, 0.02),
    (((0.55, 1.78), (0.39, 1.68), (0.23, 1.62), (0.11, 1.60)), 0.086, -20.0, 0.03),
    (((0.57, 1.81), (0.74, 1.76), (0.89, 1.74), (0.99, 1.76)), 0.076, -14.0, 0.04),
    (((0.54, 1.82), (0.37, 1.78), (0.21, 1.77), (0.09, 1.80)), 0.072, 16.0, 0.04),
)
LEAF_FOLD = 0.16

# Silvery-green epiphytic aerial roots curving from the crown
AERIAL_ROOTS = (
    (((0.57, 1.78), (0.66, 1.83), (0.74, 1.89), (0.80, 1.94)), 0.0065, 0.04),
    (((0.54, 1.79), (0.45, 1.84), (0.37, 1.89), (0.31, 1.95)), 0.0060, 0.05),
    (((0.56, 1.80), (0.60, 1.87), (0.64, 1.92), (0.66, 1.96)), 0.0055, 0.03),
)

FIBERS = 95
FIBER_ROOT = (0.56, 1.82)
FIBER_TARGETS = (
    (0.22, 0.36), (0.45, 0.65), (0.60, 0.90), (0.58, 1.22), (0.14, 1.58),
    (0.94, 1.56), (0.20, 1.05), (0.86, 1.02), (0.36, 0.80), (0.78, 1.32),
)
FIBER_WIDTH = 0.0038

# Realistic wind & botanical motion parameters
WIND_SWAY = 4.0
WIND_GUST = 1.6
WIND_ROLL = 1.1
WIND_LAG = 0.28
PEDICEL_BOB = 2.8
WING_FLUTTER = 0.045
GLOW_BREATH = 0.08
CAUSTIC, CAUSTIC_SHARPNESS = 1.0, 8

SPARKLES = 260
GLITTER = 130
GLITTER_SPREAD = 0.24
SPARK_ARM = 0.68
DETAIL_CELL = 3.2e-5

SMOKE_LIGHT = 370.0
SMOKE_LINES = (4, 11)
SMOKE_SHARPNESS = 9
SMOKE_VEIL, SMOKE_EDGE, SMOKE_WISP, SMOKE_HAZE = 0.44, 0.85, 0.78, 0.03
SMOKE_COVER = (0.18, 0.58)
SMOKE_REACH, SMOKE_AURA, SMOKE_TOP = 0.14, 1.65, 0.34

CHAR_SIZE = 8
MIN_CHAR_SIZE = 7
LINE_HEIGHT = 0.95
BOLD = True
CELL_FILL = 0.45
SMOOTHING = 0.6
BRIGHTNESS = 1.12
CHAR_GAIN = 1.0
EXPOSURE = 1.0
WHITE_POINT = (520.0, 1800.0)
NEON_SHARE = 0.46
GLOW_RADII = (2, 7, 22)
GLOW_GAINS = (0.40, 0.36, 0.24)

# Luminous Pearl-White & Magenta-Gold Moth Orchid Palette
PETAL_PEARL, PETAL_BLUSH = (242, 234, 248), (218, 142, 206)
PETAL_RIM, PETAL_THROAT = (255, 252, 255), (214, 48, 142)
PETAL_VEIN, PETAL_SPOT = (228, 178, 224), (198, 36, 126)
PETAL_LIGHT, RIM_LIGHT, THROAT_LIGHT = 0.42, 0.95, 0.56
VEIN_LIGHT = 0.32

LIP_MAGENTA, LIP_DEEP = (232, 28, 132), (142, 10, 80)
LIP_GOLD, LIP_SPOTS, LIP_CIRRI = (255, 202, 62), (255, 228, 135), (255, 142, 198)
LIP_LIGHT = 1.05
COLUMN_COLOR, COLUMN_TIP, CALLUS_GOLD = (255, 244, 232), (255, 208, 96), (255, 192, 48)

BUD_BLUSH, BUD_DEEP, BUD_LIGHT, SEAM_LIGHT = (232, 178, 216), (176, 86, 148), 0.65, 1.2
STEM_COLOR, STEM_LIGHT = (134, 190, 122), 0.45
LEAF_COLOR, LEAF_RIM, LEAF_LIGHT = (108, 174, 112), (206, 242, 186), 0.56
ROOT_COLOR, ROOT_TIP = (168, 192, 162), (198, 236, 168)
FIBER_COLORS = ((168, 216, 156), (238, 196, 244), (255, 172, 214), (255, 228, 175))
FIBER_CHANCE = (0.35, 0.30, 0.20, 0.15)
FIBER_LIGHT = 1.02

SMOKE_PLUM, SMOKE_ORCHID, SMOKE_CREST = (132, 62, 148), (212, 98, 178), (255, 204, 242)
SPARK_COLOR = (255, 248, 255)
NEON_GLOW = (236, 102, 212)
KIND_GLOW = (0.22, 0.65, 0.46, 0.74, 0.58, 0.26, 2.2, 0.62)

USERNAME = "Belyabdelilah"
HUD_SIZE = 25
HUD_MARGIN = 56
HUD_COLOR = (190, 190, 190)
HUD_DIM = (130, 130, 130)
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"


SMOKE_M, PETAL_M, GREEN_M, LIP_M, ANTHER_M, STIGMA_M, SPARK_M, PISTIL_M = range(8)
RAMPS = (" .,:;~", ".,:;+*#", ".,:;+*", ".:+*", ".:;+*", ".:+*", ".+*", "=+*")
LUMA = np.array([0.30, 0.59, 0.11], np.float32)
TAU = math.tau
HALF = HEIGHT / WIDTH / 2
LIGHT_DIR = np.array([-0.30, 0.60, 0.74], np.float32) / np.linalg.norm([-0.30, 0.60, 0.74])


def rgb(color) -> np.ndarray:
    return np.array(color, dtype=np.float32)


def normalize(v: np.ndarray) -> np.ndarray:
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def smoothstep(lo, hi, x):
    x = np.clip((x - lo) / (hi - lo), 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)


def spike(x, power: int):
    result = None
    while power:
        if power & 1:
            result = x if result is None else result * x
        power >>= 1
        if power:
            x = x * x
    return result


def mix(a, b, t):
    return a + (b - a) * np.asarray(t)[..., None]


def world(x: float, y: float, z: float = 0.0) -> np.ndarray:
    return np.array([x - 0.5, HALF - y, z], np.float32)


def rotation(axis, angle: float) -> np.ndarray:
    x, y, z = normalize(np.asarray(axis, np.float64))
    c, s, k = math.cos(angle), math.sin(angle), 1 - math.cos(angle)
    return np.array([[c + x * x * k, x * y * k - z * s, x * z * k + y * s],
                     [y * x * k + z * s, c + y * y * k, y * z * k - x * s],
                     [z * x * k - y * s, z * y * k + x * s, c + z * z * k]], np.float32)


def flower_frame(axis, spin: float) -> np.ndarray:
    # Forward-facing orchid frame: local +Z is bloom axis, local +Y is dorsal-up, local +X is wing-span
    forward = normalize(np.asarray(axis, np.float32))
    right = normalize(np.cross((0.0, 1.0, 0.0), forward))
    up = np.cross(forward, right)
    c, s = math.cos(spin), math.sin(spin)
    return np.stack([c * right + s * up, c * up - s * right, forward]).astype(np.float32)


def value_noise(x, y, seed: int):
    xi, yi = np.floor(x), np.floor(y)
    fx, fy = smoothstep(0.0, 1.0, x - xi), smoothstep(0.0, 1.0, y - yi)

    def corner(i, j):
        h = np.sin((xi + i) * 127.1 + (yi + j) * 311.7 + seed * 74.7) * 43758.5453
        return h - np.floor(h)

    top = corner(0, 0) + (corner(1, 0) - corner(0, 0)) * fx
    bottom = corner(0, 1) + (corner(1, 1) - corner(0, 1)) * fx
    return top + (bottom - top) * fy


def fbm(x, y, octaves: int, seed: int):
    total, amp, norm = 0.0, 0.5, 0.0
    for k in range(octaves):
        total = total + amp * value_noise(x, y, seed + k)
        norm += amp
        x, y, amp = x * 2.03 + 1.7, y * 2.03 + 9.2, amp * 0.5
    return total / norm


def bezier(points, n: int) -> np.ndarray:
    p = np.asarray(points, np.float32)
    t = np.linspace(0, 1, n, dtype=np.float32)[:, None]
    return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t ** 2 * p[2] + t ** 3 * p[3]


def bezier_at(points, u: float) -> np.ndarray:
    p = np.asarray(points, np.float32)
    m = 1.0 - u
    return m ** 3 * p[0] + 3 * m ** 2 * u * p[1] + 3 * m * u ** 2 * p[2] + u ** 3 * p[3]


def sheet_area(grid: np.ndarray) -> np.ndarray:
    du, dv = np.gradient(grid, axis=0), np.gradient(grid, axis=1)
    return np.linalg.norm(np.cross(du, dv), axis=-1)


def tube(path: np.ndarray, radius, around: int):
    tangent = normalize(np.gradient(path, axis=0))
    ref = np.where(np.abs(tangent[:, 2:3]) > 0.9, [[1.0, 0.0, 0.0]], [[0.0, 0.0, 1.0]]).astype(np.float32)
    side = normalize(np.cross(tangent, ref))
    up = np.cross(tangent, side)
    angle = np.linspace(0, TAU, around, endpoint=False, dtype=np.float32)
    ring = np.cos(angle)[None, :, None] * side[:, None] + np.sin(angle)[None, :, None] * up[:, None]
    radius = np.broadcast_to(np.asarray(radius, np.float32), (len(path),))
    pos = path[:, None] + radius[:, None, None] * ring
    seg = np.linalg.norm(np.gradient(path, axis=0), axis=1)
    area = np.broadcast_to((seg * radius * TAU / around)[:, None], ring.shape[:2])
    return pos.reshape(-1, 3), ring.reshape(-1, 3), area.ravel()


def box_blur(light: np.ndarray, radius: int, axis: int) -> np.ndarray:
    light = np.moveaxis(light, axis, 0)
    edge = np.zeros((radius + 1,) + light.shape[1:], light.dtype)
    total = np.cumsum(np.concatenate([edge, light, edge[:radius]]), axis=0)
    return np.moveaxis((total[2 * radius + 1:] - total[:-2 * radius - 1]) / (2 * radius + 1), 0, axis)


def soft_glow(light: np.ndarray, radius: int) -> np.ndarray:
    for axis in (0, 1, 0, 1):
        light = box_blur(light, radius, axis)
    return light


def tone(light: np.ndarray) -> np.ndarray:
    luma = light @ LUMA
    shown = 255.0 * (1.0 - np.exp(-luma * (EXPOSURE / 255.0)))
    color = light * (shown / np.maximum(luma, 1e-3))[:, None]
    color = mix(color, np.repeat(shown[:, None], 3, 1), 0.85 * smoothstep(*WHITE_POINT, luma))
    return np.clip(color, 0, 255)


def wind_matrix(phase: float, flex: float, lag: float) -> np.ndarray:
    """Multi-harmonic breeze rotation matching bend_points exactly."""
    p = phase - WIND_LAG * lag
    sway = math.radians(WIND_SWAY * math.sin(p) + WIND_GUST * math.sin(2.0 * p + 0.7)) * flex
    roll = math.radians(WIND_ROLL * math.sin(p + 1.1) + 0.45 * math.sin(3.0 * p)) * flex
    return rotation((0, 0, 1), roll) @ rotation((0, 1, 0), sway)


def bend_points(points: np.ndarray, pivot: np.ndarray, flex: np.ndarray, lag: np.ndarray, phase: float) -> np.ndarray:
    """Apply vectorized cantilevered wind bend + traveling phase lag to 3D geometry."""
    p = phase - WIND_LAG * lag
    sway = np.radians(WIND_SWAY * np.sin(p) + WIND_GUST * np.sin(2.0 * p + 0.7)) * flex
    roll = np.radians(WIND_ROLL * np.sin(p + 1.1) + 0.45 * np.sin(3.0 * p)) * flex
    rel = points - pivot
    cs, sn = np.cos(sway), np.sin(sway)
    x1 = rel[:, 0] * cs + rel[:, 2] * sn
    z1 = -rel[:, 0] * sn + rel[:, 2] * cs
    cr, sr = np.cos(roll), np.sin(roll)
    return np.stack([x1 * cr - rel[:, 1] * sr, x1 * sr + rel[:, 1] * cr, z1], 1).astype(np.float32) + pivot


class MothOrchid:
    """Detailed Phalaenopsis: dorsal & lateral sepals, broad moth wings, 3-lobed lip + cirri, callus & column."""

    # (role, base_angle_deg, length, width, open_tilt_deg, closed_tilt_deg, cup, delay)
    PARTS = (
        ("dorsal", 90.0, 0.88, 0.34, 72.0, 14.0, 0.11, 0.00),     # Upright hooded dorsal sepal
        ("lat_sep", -128.0, 0.84, 0.29, 78.0, 14.0, 0.09, 0.04),  # Left lateral sepal
        ("lat_sep", -52.0, 0.84, 0.29, 78.0, 14.0, 0.09, 0.04),   # Right lateral sepal
        ("wing", 162.0, 0.96, 0.58, 86.0, 10.0, 0.12, 0.10),      # Left broad moth wing
        ("wing", 18.0, 0.96, 0.58, 86.0, 10.0, 0.12, 0.10),       # Right broad moth wing
        ("lip_mid", -90.0, 0.56, 0.32, 42.0, 6.0, -0.15, 0.16),   # Protruding central labellum mid-lobe
        ("lip_side", -142.0, 0.34, 0.18, 28.0, 6.0, 0.18, 0.15),  # Left upturned lip lateral lobe
        ("lip_side", -38.0, 0.34, 0.18, 28.0, 6.0, 0.18, 0.15),   # Right upturned lip lateral lobe
    )

    def __init__(self, spec, spike_pts, rng, detail: float):
        u, offset_xy, z_off, axis, size, spin, times = spec
        base_pt = bezier_at(spike_pts, u)
        self.u = u
        self.flex = float(u ** 1.45)
        self.center = world(float(base_pt[0]) + offset_xy[0], float(base_pt[1]) + offset_xy[1], SPIKE_DEPTH + z_off)
        self.size = size
        self.times = times
        self.frame = flower_frame(axis, math.radians(spin))
        self.offset = rng.uniform(0, TAU)
        self.bob_axis = normalize(np.array([math.cos(self.offset), 0.35, math.sin(self.offset)], np.float32))
        self.steps = (max(14, round(80 * detail)), max(12, round(30 * detail)))

        parts = [self._build_part(p, rng) for p in self.PARTS]
        (self.dir_xy, self.rad, self.cup, self.open_tilt, self.closed_tilt,
         self.delay, self.s, self.is_lip, self.color, self.shimmer) = (np.concatenate(x) for x in zip(*parts))

        grid = self.local(1.0).reshape(len(self.PARTS), *self.steps, 3)
        self.area = np.concatenate([sheet_area(g).ravel() for g in grid]).astype(np.float32)
        self._build_column_and_cirri(rng)

    def _build_part(self, part, rng):
        role, angle_deg, length, width, open_tilt, closed_tilt, cup_amt, delay = part
        s, v = (g.ravel().astype(np.float32) for g in
                np.meshgrid(np.linspace(0, 1, self.steps[0]), np.linspace(-1, 1, self.steps[1]), indexing="ij"))
        a = np.abs(v)
        if role == "wing":
            # Broad, rounded kidney/moth-wing petal shape
            shape = np.maximum(np.sin(math.pi * (0.04 + 0.96 * s) ** 0.70), 0.0) ** 0.52
            shape = shape * (0.68 + 0.38 * smoothstep(0.22, 0.80, s))
        elif role == "lip_mid":
            # Spade-shaped protruding mid-lobe narrowing toward the anchor tip
            shape = np.maximum(np.sin(math.pi * (0.06 + 0.94 * s) ** 0.82), 0.0) ** 0.65 * (1.0 - 0.38 * s ** 1.6)
        elif role == "lip_side":
            # Cupped upright lateral lobe flanking the column
            shape = np.maximum(np.sin(math.pi * (0.08 + 0.92 * s) ** 0.78), 0.0) ** 0.60
        else:
            # Rounded-oval dorsal or lateral sepal
            shape = np.maximum(np.sin(math.pi * (0.05 + 0.95 * s) ** 0.86), 0.0) ** 0.70

        rad = s * length
        across = v * shape * width
        cup = cup_amt * (v ** 2) * shape + (0.045 * np.sin(math.pi * s) if role.startswith("lip") else 0.0)

        angle = math.radians(angle_deg) + rng.uniform(-0.02, 0.02)
        ca, sa = math.cos(angle), math.sin(angle)
        dir_xy = np.stack([ca * rad - sa * across, sa * rad + ca * across], 1).astype(np.float32)

        if role.startswith("lip"):
            # Rich magenta-crimson labellum with golden throat stripes & nectar spots
            spots = np.maximum(0.0, np.sin(20.0 * s) * np.cos(16.0 * v)) ** 4
            stripes = spike(0.5 + 0.5 * np.cos(math.pi * 6.0 * v), 8) * smoothstep(0.05, 0.55, s)
            color = mix(rgb(LIP_MAGENTA), rgb(LIP_DEEP), 0.55 * smoothstep(0.25, 0.85, a))
            color = mix(color, rgb(LIP_GOLD), 0.90 * smoothstep(0.45, 0.06, s))
            color = mix(color, rgb(LIP_SPOTS), np.clip(0.85 * spots * smoothstep(0.15, 0.60, s) + 0.45 * stripes, 0, 1))
            color = color * (LIP_LIGHT * (0.88 + 0.45 * smoothstep(0.15, 0.85, s)))[..., None]
            is_lip = np.ones(len(s), dtype=np.int64)
        else:
            # Pearl-white petals with delicate blush throat, translucent veins & basal spotting
            throat = smoothstep(0.32, 0.02, s)
            blush = smoothstep(0.55, 0.10, s) * np.exp(-(v / 0.55) ** 2)
            rim = np.maximum(smoothstep(0.90, 1.0, a), smoothstep(0.94, 1.0, s))
            vein = spike(0.5 + 0.5 * np.cos(math.pi * 7.0 * v + 1.2 * s * np.sign(v)), 10) * smoothstep(0.08, 0.32, s) * smoothstep(0.96, 0.65, s)
            color = mix(rgb(PETAL_PEARL), rgb(PETAL_BLUSH), 0.46 * blush)
            color = mix(color, rgb(PETAL_VEIN), 0.42 * vein)
            if role == "lat_sep":
                # Characteristic magenta basal freckles on Phalaenopsis lateral sepals
                freckle = np.maximum(0.0, np.sin(26.0 * s + 1.3) * np.cos(18.0 * v)) ** 6 * smoothstep(0.45, 0.08, s)
                color = mix(color, rgb(PETAL_SPOT), 0.85 * freckle)
            color = mix(color, rgb(PETAL_THROAT), 0.58 * throat)
            color = mix(color, rgb(PETAL_RIM), rim)
            light = PETAL_LIGHT * (0.82 + 0.36 * smoothstep(0.2, 0.9, a)) + RIM_LIGHT * rim + THROAT_LIGHT * throat + VEIN_LIGHT * vein * 0.48
            color = color * light[..., None]
            is_lip = np.zeros(len(s), dtype=np.int64)

        shimmer = fbm(s * 4.5 + 2.3, v * 2.5 + 5.1, 3, 60 + int(abs(angle_deg)) % 50)
        n = len(s)
        return (dir_xy, rad.astype(np.float32), cup.astype(np.float32),
                np.full(n, math.radians(open_tilt), np.float32),
                np.full(n, math.radians(closed_tilt), np.float32),
                np.full(n, delay, np.float32), s, is_lip, color.astype(np.float32), shimmer.astype(np.float32))

    def _build_column_and_cirri(self, rng):
        # 1. Central waxy column (gynostemium) + bilobed golden callus at the lip throat
        ball = normalize(rng.normal(0, 1, (360, 3)).astype(np.float32))
        col_pos = ball * np.array([0.072, 0.062, 0.11], np.float32) + np.array([0.0, 0.025, 0.09], np.float32)
        tip = smoothstep(0.11, 0.18, col_pos[:, 2])
        col_col = mix(rgb(COLUMN_COLOR), rgb(COLUMN_TIP), tip).astype(np.float32)

        callus_pts = normalize(rng.normal(0, 1, (160, 3)).astype(np.float32))
        cal_pos = callus_pts * np.array([0.055, 0.036, 0.045], np.float32) + np.array([0.0, -0.055, 0.12], np.float32)
        cal_col = np.tile(rgb(CALLUS_GOLD), (len(cal_pos), 1))

        self.col_pos = np.concatenate([col_pos, cal_pos]).astype(np.float32)
        self.col_nrm = np.concatenate([ball, callus_pts]).astype(np.float32)
        self.col_color = np.concatenate([col_col, cal_col]).astype(np.float32)

        # 2. Two delicate curling cirri ("moth antennae") at the tip of the labellum
        cirri = []
        mid_tilt = math.radians(42.0)
        lip_tip = np.array([0.0, -0.54 * math.sin(mid_tilt), 0.54 * math.cos(mid_tilt)], np.float32)
        for sign in (-1.0, 1.0):
            path = bezier([
                lip_tip + np.array([sign * 0.025, 0.0, 0.0], np.float32),
                lip_tip + np.array([sign * 0.10, -0.08, 0.06], np.float32),
                lip_tip + np.array([sign * 0.19, -0.02, 0.12], np.float32),
                lip_tip + np.array([sign * 0.14, 0.08, 0.08], np.float32),
            ], 24)
            pos, _, area = tube(path, np.linspace(0.011, 0.004, 24), 6)
            cirri.append((pos, area))
        self.cirri_pos = np.concatenate([c[0] for c in cirri]).astype(np.float32)
        cirri_area = np.concatenate([c[1] for c in cirri]).astype(np.float32)
        self.cirri_color = np.tile(rgb(LIP_CIRRI), (len(self.cirri_pos), 1)) * (2.6 * cirri_area * self.size ** 2)[:, None]

    def local(self, bloom: float) -> np.ndarray:
        part_bloom = np.clip((bloom - self.delay) / np.maximum(1.0 - self.delay, 1e-3), 0.0, 1.0)
        part_bloom = part_bloom * part_bloom * (3.0 - 2.0 * part_bloom)
        tilt = self.closed_tilt + (self.open_tilt - self.closed_tilt) * part_bloom
        xy_scale = np.sin(tilt)
        z = self.rad * np.cos(tilt) + self.cup * part_bloom
        return np.stack([self.dir_xy[:, 0] * xy_scale, self.dir_xy[:, 1] * xy_scale, z], 1) * self.size

    def state(self, seconds: float, phase: float):
        t0, t1 = self.times
        span = t1 - t0
        fill = (seconds - t0) / span * 1.25
        flutter = 1.0 - 0.5 * WING_FLUTTER * (1.0 - math.cos(2.0 * phase + self.offset))
        bloom = float(smoothstep(t0 + 0.18 * span, t1, seconds)) * flutter
        glow = 1.0 + GLOW_BREATH * math.sin(phase + self.offset)
        return fill, bloom, glow

    def placement(self, phase: float):
        wind = wind_matrix(phase, self.flex, self.u)
        bob = rotation(self.bob_axis, math.radians(PEDICEL_BOB) * math.sin(2.0 * phase + self.offset))
        pivot = world(*FIBER_ROOT)
        center = (self.center - pivot) @ wind.T + pivot
        return self.frame @ bob.T @ wind.T, center


class Bud:
    def __init__(self, spec, spike_pts, rng, detail: float):
        u, offset_xy, z_off, axis, length, radius, self.times = spec
        base_pt = bezier_at(spike_pts, u)
        self.u = u
        self.flex = float(u ** 1.45)
        self.base = world(float(base_pt[0]) + offset_xy[0], float(base_pt[1]) + offset_xy[1], SPIKE_DEPTH + z_off)
        frame = flower_frame(axis, 0.0)
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.0, math.sin(self.offset))
        s, a = np.meshgrid(np.linspace(0, 1, round(90 * detail), dtype=np.float32),
                           np.linspace(0, TAU, round(80 * detail), endpoint=False, dtype=np.float32),
                           indexing="ij")
        lobes = 1 + 0.06 * np.cos(3 * a)
        r = radius * np.maximum(np.maximum(np.sin(math.pi * s ** 0.75), 0) ** 0.6 * lobes, 0.16 * (1 - s))
        grid = np.stack([r * np.cos(a), r * np.sin(a), s * length], -1) @ frame
        self.pos = grid.reshape(-1, 3).astype(np.float32)
        self.s = s.ravel()
        seam = np.exp(-(1 + np.cos(3 * a)) / 0.08)
        color = mix(rgb(BUD_DEEP), rgb(BUD_BLUSH), smoothstep(0.20, 0.85, s))
        color = mix(color, rgb(PETAL_RIM), np.maximum(seam, smoothstep(0.86, 1.0, s)))
        color = mix(color, rgb(STEM_COLOR), smoothstep(0.18, 0.02, s))
        light = BUD_LIGHT * (1 + SEAM_LIGHT * seam + 0.6 * smoothstep(0.82, 1.0, s))
        self.color = (color * light[..., None]).reshape(-1, 3).astype(np.float32)
        self.area = sheet_area(grid).ravel().astype(np.float32)

    def placement(self, phase: float):
        wind = wind_matrix(phase, self.flex, self.u)
        bob = rotation(self.nod_axis, math.radians(PEDICEL_BOB) * math.sin(2.0 * phase + self.offset))
        pivot = world(*FIBER_ROOT)
        return bob.T @ wind.T, (self.base - pivot) @ wind.T + pivot


class Greenery:
    def __init__(self, rng, detail: float):
        self.detail = detail
        parts = [self._spike()]
        parts += [self._pedicel(u, off, z_off, t0, t1) for u, off, z_off, _, _, _, (t0, t1) in ORCHIDS]
        parts += [self._pedicel(u, off, z_off, t0 - 0.6, t0 + 0.2) for u, off, z_off, _, _, _, (t0, t1) in BUDS]
        parts += [self._leaf(*leaf) for leaf in LEAVES]
        parts += [self._root(*root) for root in AERIAL_ROOTS]
        parts += [self._fiber(i, rng) for i in range(FIBERS)]
        self.pos, self.color, self.area, self.u, self.start, self.length, self.flex, self.lag = (
            np.concatenate(p).astype(np.float32) for p in zip(*parts))

    @staticmethod
    def _timed(n, start, length):
        return np.full(n, start, np.float32), np.full(n, length, np.float32)

    def _spike(self):
        around = max(10, round(22 * self.detail))
        n = round(260 * self.detail)
        path = bezier([world(x, y, SPIKE_DEPTH) for x, y in SPIKE_POINTS], n)
        radius = np.linspace(0.0115, 0.0052, n, dtype=np.float32)
        pos, _, area = tube(path, radius, around)
        s = np.linspace(0, 1, n, dtype=np.float32)
        u = np.repeat(1.0 - s, around)
        flex = np.repeat(s ** 1.45, around)
        lag = np.repeat(s, around)
        color = np.tile(rgb(STEM_COLOR) * STEM_LIGHT, (len(pos), 1))
        return (pos, color, area, u, *self._timed(len(pos), STEM_TIMES[0], STEM_TIMES[1] - STEM_TIMES[0]), flex, lag)

    def _pedicel(self, u_node: float, offset_xy, z_off: float, t0: float, t1: float):
        """Short curved flower stalk connecting the main spike node to each blossom or bud."""
        around = max(6, round(10 * self.detail))
        n = max(18, round(36 * self.detail))
        p_node = bezier_at(SPIKE_POINTS, u_node)
        start = world(float(p_node[0]), float(p_node[1]), SPIKE_DEPTH)
        end = world(float(p_node[0]) + offset_xy[0], float(p_node[1]) + offset_xy[1], SPIKE_DEPTH + z_off)
        mid1 = start * 0.65 + end * 0.35 + np.array([0.0, 0.012, 0.005], np.float32)
        mid2 = start * 0.25 + end * 0.75 + np.array([0.0, 0.008, 0.012], np.float32)
        path = bezier([start, mid1, mid2, end], n)
        pos, _, area = tube(path, np.linspace(0.0055, 0.0042, n, dtype=np.float32), around)
        s = np.linspace(0, 1, n, dtype=np.float32)
        u = np.repeat(1.0 - s, around)
        flex = np.full(len(pos), u_node ** 1.45, np.float32)
        lag = np.full(len(pos), u_node, np.float32)
        color = np.tile(rgb(STEM_COLOR) * (STEM_LIGHT * 1.05), (len(pos), 1))
        return (pos, color, area, u, *self._timed(len(pos), max(0.2, t0 - 0.5), max(0.4, (t1 - t0) * 0.6)), flex, lag)

    def _leaf(self, points, width, twist, depth):
        n, m = round(140 * self.detail), max(12, round(24 * self.detail))
        path = bezier([world(x, y, depth) for x, y in points], n)
        s = np.linspace(0, 1, n, dtype=np.float32)
        v = np.linspace(-1, 1, m, dtype=np.float32)
        tangent = normalize(np.gradient(path, axis=0))
        side0 = normalize(np.cross(tangent, (0.0, 0.0, 1.0)))
        normal0 = np.cross(tangent, side0)
        turn = np.radians(twist) * s[:, None]
        side = np.cos(turn) * side0 + np.sin(turn) * normal0
        normal = np.cos(turn) * normal0 - np.sin(turn) * side0
        # Thick, broad paddle-shaped Phalaenopsis leaf with distinct central midrib keel
        half = width * np.maximum(np.sin(math.pi * (0.08 + 0.92 * s) ** 0.72), 0) ** 0.55
        across = v[None, :, None] * half[:, None, None]
        keel = LEAF_FOLD * np.abs(across) - 0.012 * np.exp(-(v / 0.14) ** 2)[None, :, None]
        grid = path[:, None] + across * side[:, None] + keel * normal[:, None]
        rim = smoothstep(0.78, 1.0, np.abs(v))[None].repeat(n, 0)
        mid = np.exp(-(v / 0.10) ** 2)[None].repeat(n, 0)
        color = mix(rgb(LEAF_COLOR), rgb(LEAF_RIM), np.maximum(rim, 0.45 * mid)) * (LEAF_LIGHT * (1 + 1.3 * rim + 0.65 * mid))[..., None]
        u = np.repeat(s, m)
        flex = np.repeat(0.18 * s, m)
        lag = np.repeat(0.10 * s, m)
        return (grid.reshape(-1, 3), color.reshape(-1, 3), sheet_area(grid).ravel(), u,
                *self._timed(n * m, LEAF_TIMES[0], LEAF_TIMES[1] - LEAF_TIMES[0]), flex, lag)

    def _root(self, points, radius, depth):
        around = max(6, round(12 * self.detail))
        n = round(90 * self.detail)
        path = bezier([world(x, y, depth) for x, y in points], n)
        pos, _, area = tube(path, np.linspace(radius, radius * 0.78, n, dtype=np.float32), around)
        s = np.linspace(0, 1, n, dtype=np.float32)
        u = np.repeat(s, around)
        tip = smoothstep(0.75, 1.0, u)
        color = mix(rgb(ROOT_COLOR), rgb(ROOT_TIP), tip) * 0.52
        flex = np.repeat(0.10 * s, around)
        lag = np.zeros(len(pos), np.float32)
        return (pos, color, area, u, *self._timed(len(pos), ROOT_TIMES[0], ROOT_TIMES[1] - ROOT_TIMES[0]), flex, lag)

    def _fiber(self, i: int, rng):
        n = round(220 * self.detail)
        target = np.array(FIBER_TARGETS[i % len(FIBER_TARGETS)]) + rng.normal(0, 0.035, 2)
        root = np.array(FIBER_ROOT) + (rng.normal(0, 0.018), 0.0)
        lift = (rng.normal(0, 0.05), -rng.uniform(0.25, 0.5))
        bend = (rng.normal(0, 0.10), rng.uniform(0.08, 0.3))
        depth = rng.uniform(-0.06, 0.06)
        path = bezier([world(*root, depth), world(*(root + lift), depth), world(*(target + bend), depth),
                       world(*target, depth)], n)
        u = np.linspace(0, 1, n, dtype=np.float32)
        tangent = normalize(np.gradient(path, axis=0))
        across = np.stack([-tangent[:, 1], tangent[:, 0], np.zeros(n, np.float32)], 1)
        wave = rng.uniform(0.008, 0.032) * np.sin(TAU * rng.uniform(1.0, 2.6) * u + rng.uniform(0, TAU)) * np.sin(math.pi * u)
        path = path + across * wave[:, None]
        seg = np.linalg.norm(np.gradient(path, axis=0), axis=1)
        strength = FIBER_LIGHT * rng.uniform(0.15, 1.0) ** 1.6 * smoothstep(1.0, 0.75, u) * smoothstep(0.0, 0.1, u)
        color = rgb(FIBER_COLORS[rng.choice(len(FIBER_COLORS), p=FIBER_CHANCE)])
        start = rng.uniform(*FIBER_TIMES[0])
        length = rng.uniform(*FIBER_TIMES[1])
        return (path, color[None] * strength[:, None], seg * FIBER_WIDTH, u, *self._timed(n, start, length), 0.45 * u, 0.3 * u)


class Smoke:
    def __init__(self, x, y, aura):
        w1, w2 = fbm(x * 1.6, y * 1.6, 4, 21), fbm(x * 1.6 + 5.2, y * 1.6 + 1.3, 4, 23)
        self.n0 = fbm(x * 1.8 + 1.4 * w1, y * 0.7 + 1.2 * w2, 5, 25)
        self.n1 = fbm(x * 2.4 + 1.6 * w2, y * 0.55 - 0.8 * w1, 4, 29)
        self.q1, self.q2 = fbm(x * 2.0, y * 2.0, 3, 31) - 0.5, fbm(x * 2.0 + 3.3, y * 2.0, 3, 37) - 0.5
        self.r0, self.r1 = fbm(x * 3.0 + 2.0 * w2, y * 2.4, 3, 45), fbm(x * 3.6, y * 3.0 + 2.0 * w1, 3, 47)
        density = smoothstep(*SMOKE_COVER, fbm(x * 1.1 + 0.6 * w1, y * 0.8, 4, 41))
        envelope = SMOKE_AURA * aura ** 0.8 * smoothstep(1.95, 1.40, y) + SMOKE_TOP * smoothstep(0.50, 0.0, y)
        self.strength = (SMOKE_LIGHT * density * envelope).astype(np.float32)
        tint = fbm(x * 2.0 + 9.0, y * 2.0, 3, 43)
        self.color = mix(rgb(SMOKE_PLUM), rgb(SMOKE_ORCHID), smoothstep(0.35, 0.65, tint)) / 255.0
        self.crest = rgb(SMOKE_CREST) / 255.0 - self.color
        self.delay = SMOKE_TIMES[1] * np.clip((HALF * 2 - y) / (HALF * 2), 0, 1)

    def light(self, seconds: float, phase: float) -> np.ndarray:
        c, s = math.cos(phase), math.sin(phase)
        a = TAU * SMOKE_LINES[0] * self.n0 + 1.2 * (self.q1 * c + self.q2 * s) - phase
        b = TAU * SMOKE_LINES[1] * self.n1 + 0.8 * (self.q2 * c - self.q1 * s) - 2 * phase
        gate_a = smoothstep(0.25, 0.95, 0.5 + 0.5 * np.cos(TAU * 2 * self.r0 + phase))
        gate_b = smoothstep(0.25, 0.95, 0.5 + 0.5 * np.cos(TAU * 2 * self.r1 - phase))
        wave = 0.5 + 0.5 * np.cos(a)
        veil = (0.5 + 0.5 * gate_a) * smoothstep(0.50, 0.95, wave)
        edge = (0.3 + 0.7 * gate_a) * np.exp(-((wave - 0.55) / 0.07) ** 2)
        wisp = (0.2 + 0.8 * veil) * gate_b * spike(0.5 + 0.5 * np.cos(b), SMOKE_SHARPNESS)
        strength = self.strength * (SMOKE_VEIL * veil + SMOKE_EDGE * edge + SMOKE_WISP * wisp + SMOKE_HAZE)
        wisp = edge + wisp
        if seconds < SMOKE_TIMES[0] + SMOKE_TIMES[1] + SMOKE_TIMES[2]:
            strength = strength * smoothstep(0.0, SMOKE_TIMES[2], seconds - SMOKE_TIMES[0] - self.delay)
        return (self.color + self.crest * np.minimum(0.8 * wisp, 0.6)[:, None]) * strength[:, None]


class Scene:
    def __init__(self, width: int, height: int, cell_w: int, cell_h: int):
        self.cols, self.rows = width // cell_w, height // cell_h
        self.count = self.cols * self.rows
        self.unit = (cell_w / width, cell_h / width)
        self.cell_area = self.unit[0] * self.unit[1] * VIEW_WIDTH ** 2
        rng = np.random.default_rng(SEED)
        detail = float(np.clip(math.sqrt(DETAIL_CELL / self.cell_area), 0.45, 1.5))
        self.orchids = [MothOrchid(spec, SPIKE_POINTS, rng, detail) for spec in ORCHIDS]
        self.buds = [Bud(spec, SPIKE_POINTS, rng, detail) for spec in BUDS]
        self.green = Greenery(rng, detail)
        self.pivot = world(*FIBER_ROOT)
        for orchid in self.orchids:
            orchid.paint = orchid.color * (orchid.area / self.cell_area)[:, None]
            orchid.cirri_paint = orchid.cirri_color / self.cell_area
        for bud in self.buds:
            bud.paint = bud.color * (bud.area / self.cell_area)[:, None]
        self.green_paint = self.green.color * (self.green.area / self.cell_area)[:, None]
        sx = (np.arange(self.cols) + 0.5) * self.unit[0]
        sy = (np.arange(self.rows) + 0.5) * self.unit[1]
        x, y = np.meshgrid(0.5 + (sx - 0.5) * VIEW_WIDTH, HALF + (sy - HALF) * VIEW_WIDTH)
        self.smoke = Smoke(x.ravel(), y.ravel(), self._aura())
        picks = (rng.random((SPARKLES, len(self.orchids))) * [len(o.s) for o in self.orchids]).astype(np.int64)
        self.sparkles = [(np.flatnonzero(rng.random(SPARKLES) < 0.30), picks[:, i]) for i in range(len(self.orchids))]
        self.spark_rate = rng.integers(1, 4, SPARKLES)
        self.spark_offset = rng.uniform(0, TAU, SPARKLES)
        self.spark_start = rng.uniform(*SPARKLE_TIMES, SPARKLES)
        dust = np.random.default_rng(SEED + 7)
        home = np.array([o.center for o in self.orchids] + [b.base for b in self.buds], np.float32)
        self.glitter_pos = home[dust.integers(0, len(home), GLITTER)] + dust.normal(0, GLITTER_SPREAD, (GLITTER, 3)).astype(np.float32) * [1.0, 1.25, 0.3]
        self.glitter_rate = dust.integers(1, 4, GLITTER)
        self.glitter_offset = dust.uniform(0, TAU, GLITTER)
        self.glitter_start = dust.uniform(*SPARKLE_TIMES, GLITTER)

    def _aura(self) -> np.ndarray:
        light = np.zeros(self.count, np.float32)
        for orchid in self.orchids:
            cell, ok = self._cells(orchid.local(1.0) @ orchid.frame + orchid.center)
            light += np.bincount(cell[ok], orchid.area[ok], self.count)
        for bud in self.buds:
            cell, ok = self._cells(bud.pos + bud.base)
            light += np.bincount(cell[ok], bud.area[ok], self.count)
        aura = soft_glow(light.reshape(self.rows, self.cols), max(2, round(SMOKE_REACH / self.unit[0])))
        return np.sqrt(np.clip(aura / max(1e-6, float(np.percentile(aura, 99.5))), 0, 1)).ravel()

    def _cells(self, pos: np.ndarray):
        col = np.floor((0.5 + pos[:, 0] / VIEW_WIDTH) / self.unit[0]).astype(np.int64)
        row = np.floor((HALF - pos[:, 1] / VIEW_WIDTH) / self.unit[1]).astype(np.int64)
        ok = (col >= 0) & (col < self.cols) & (row >= 0) & (row < self.rows)
        return row * self.cols + col, ok

    def _splat(self, pos: np.ndarray, paint: np.ndarray, group: int) -> None:
        self.batch.append((pos, paint, np.full(len(pos), group * self.count, np.int64)))

    def _flush(self, smoke: np.ndarray):
        pos, paint, group = (np.concatenate(p) for p in zip(*self.batch))
        cell, ok = self._cells(pos)
        cell[~ok] = self.count
        light = smoke.T.copy()
        for c in range(3):
            light[c] += np.bincount(cell, paint[:, c], self.count + 1)[:-1]
        cell[~ok] = -1
        groups = np.bincount(np.where(ok, cell + group, 4 * self.count), paint @ LUMA, 4 * self.count + 1)[:-1].reshape(4, self.count)
        groups[SMOKE_M] += smoke @ LUMA
        grid = light.reshape(3, self.rows, self.cols)
        soft = box_blur(box_blur(grid, 1, 1), 1, 2)
        light = (grid + SMOOTHING * (soft - grid)).reshape(3, -1)
        return tone(light.T), np.argmax(groups, axis=0).astype(np.int64)

    def render(self, seconds: float):
        phase = TAU * (seconds - INTRO_SECONDS) / LOOP_SECONDS
        self.batch = []
        self._greenery(seconds, phase)
        self._buds(seconds, phase)
        opaque, sparks, blooms, glows = [], [], [], []
        for i, orchid in enumerate(self.orchids):
            fill, bloom, glow = orchid.state(seconds, phase)
            blooms.append(bloom)
            glows.append(glow * min(1.0, max(fill, 0.0)))
            if fill <= 0:
                continue
            matrix, origin = orchid.placement(phase)
            pos = orchid.local(bloom) @ matrix + origin
            light = glow * (0.32 + 0.68 * bloom ** 2) * (1 + CAUSTIC * spike(0.5 + 0.5 * np.cos(TAU * 4 * orchid.shimmer - phase), CAUSTIC_SHARPNESS))
            if fill < 1.6:
                light = light * (smoothstep(orchid.s, orchid.s + 0.15, fill) + FILL_HEAD * np.exp(-((fill - orchid.s - 0.08) / 0.07) ** 2))
            petals = orchid.is_lip == 0
            lips = ~petals
            self._splat(pos[petals], (orchid.paint * light[:, None])[petals], PETAL_M)
            self._splat(pos[lips], (orchid.paint * light[:, None])[lips], LIP_M)
            if bloom > 0.45:
                cirri_fade = float(smoothstep(0.45, 0.90, bloom))
                self._splat((orchid.cirri_pos * orchid.size) @ matrix + origin, orchid.cirri_paint * cirri_fade * glow, LIP_M)
            if bloom > 0.35:
                opaque.append(self._column(orchid, matrix, origin, float(smoothstep(0.35, 0.80, bloom))))
            chosen, index = self.sparkles[i]
            sparks.append((pos[index[chosen]], chosen))
        color, kind = self._flush(self.smoke.light(seconds, phase))
        for cell, shade, part, alpha in opaque:
            target = np.minimum(shade, 255)
            color[cell] = color[cell] + alpha[:, None] * (target - color[cell])
            kind[cell] = np.where(alpha > 0.35, part, kind[cell])
        self._sparkle(color, kind, sparks, seconds, phase)
        self._glitter(color, kind, seconds, phase)
        neon = mix(color, rgb(NEON_GLOW) * (color @ LUMA / 255.0)[:, None], NEON_SHARE)
        emit = neon * np.array(KIND_GLOW, np.float32)[kind][:, None]
        return (color.reshape(self.rows, self.cols, 3), kind.reshape(self.rows, self.cols), emit.reshape(self.rows, self.cols, 3),
                float(np.mean(blooms)), float(np.mean(glows)))

    def _greenery(self, seconds: float, phase: float) -> None:
        g = self.green
        pos = bend_points(g.pos, self.pivot, g.flex, g.lag, phase)
        paint = self.green_paint
        if seconds < INTRO_SECONDS:
            front = (seconds - g.start) / g.length * 1.15
            paint = paint * (smoothstep(g.u, g.u + 0.08, front) + 2.0 * FILL_HEAD * np.exp(-((front - g.u - 0.05) / 0.04) ** 2))[:, None]
        self._splat(pos, paint, GREEN_M)

    def _buds(self, seconds: float, phase: float) -> None:
        for bud in self.buds:
            t0, t1 = bud.times
            fill = (seconds - t0) / (t1 - t0) * 1.2
            if fill <= 0:
                continue
            matrix, origin = bud.placement(phase)
            light = 1 + GLOW_BREATH * math.sin(phase + bud.offset)
            paint = bud.paint * light
            if fill < 1.5:
                paint = paint * (smoothstep(bud.s, bud.s + 0.12, fill) + FILL_HEAD * np.exp(-((fill - bud.s - 0.06) / 0.06) ** 2))[:, None]
            self._splat(bud.pos @ matrix + origin, paint, PETAL_M)

    def _column(self, orchid: MothOrchid, matrix, origin, fade: float):
        pos = (orchid.col_pos * orchid.size) @ matrix + origin
        normal = orchid.col_nrm @ matrix
        cell, ok = self._cells(pos)
        shade = 0.35 + 0.65 * np.clip(normal @ LIGHT_DIR, 0, 1)
        color = orchid.col_color * shade[:, None]
        order = np.lexsort((pos[ok, 2], cell[ok]))
        cell, color = cell[ok][order], color[ok][order]
        last = np.flatnonzero(np.append(cell[1:] != cell[:-1], True))
        alpha = np.full(len(last), fade * 0.92, np.float32)
        part = np.full(len(last), STIGMA_M, np.int64)
        return cell[last], color[last], part, alpha

    def _sparkle(self, color, kind, sparks, seconds: float, phase: float) -> None:
        for pos, chosen in sparks:
            twinkle = smoothstep(0.6, 1.0, 0.5 + 0.5 * np.sin(self.spark_rate[chosen] * phase + self.spark_offset[chosen]))
            twinkle = twinkle * smoothstep(self.spark_start[chosen], self.spark_start[chosen] + 0.3, seconds)
            self._star(color, kind, pos, twinkle)

    def _glitter(self, color, kind, seconds: float, phase: float) -> None:
        twinkle = smoothstep(0.55, 1.0, 0.5 + 0.5 * np.sin(self.glitter_rate * phase + self.glitter_offset))
        twinkle = twinkle * smoothstep(self.glitter_start, self.glitter_start + 0.3, seconds)
        drift = 0.015 * np.stack([np.sin(phase + self.glitter_offset), np.cos(phase + 2 * self.glitter_offset), 0 * self.glitter_offset], 1)
        self._star(color, kind, self.glitter_pos + drift.astype(np.float32), twinkle)

    def _star(self, color, kind, pos, twinkle) -> None:
        cell, ok = self._cells(pos)
        ok &= twinkle > 0.05
        cell, twinkle = cell[ok], twinkle[ok]
        col = cell % self.cols
        row = cell // self.cols
        arms = [(0, 0, 1.0)] + [(dx * reach, dy * reach, SPARK_ARM ** reach) for reach in (1, 2) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        for dx, dy, weight in arms:
            inside = (col + dx >= 0) & (col + dx < self.cols) & (row + dy >= 0) & (row + dy < self.rows)
            target = cell[inside] + dy * self.cols + dx
            spark = rgb(SPARK_COLOR) * (weight * twinkle[inside])[:, None]
            brighter = spark @ LUMA > color[target] @ LUMA
            color[target[brighter]] = np.maximum(color[target[brighter]], spark[brighter])
            kind[target[brighter]] = SPARK_M


def load_font(size: int, bold: bool = False) -> pygame.font.Font:
    return pygame.font.Font(pygame.font.match_font(FONT_NAMES, bold=bold), size)


class Painter:
    def __init__(self, width: int, height: int):
        self.k = width / WIDTH
        self.size = (width, height)
        self.canvas = pygame.Surface(self.size, 0, 32)
        size = max(MIN_CHAR_SIZE, round(CHAR_SIZE * self.k))
        font = load_font(size, BOLD)
        self.cell_w = font.size("0")[0]
        self.cell_h = max(1, round(size * LINE_HEIGHT))
        self.hud_font = load_font(max(11, round(HUD_SIZE * self.k)))
        self.scene = Scene(width, height, self.cell_w, self.cell_h)
        self.grid_size = (self.scene.cols * self.cell_w, self.scene.rows * self.cell_h)
        self.mask = pygame.Surface(self.grid_size, 0, 32)
        self._build_atlas(font)

    def _build_atlas(self, font: pygame.font.Font) -> None:
        chars = sorted(set(" " + "".join(RAMPS)))
        self.blank = chars.index(" ")
        self.atlas = np.zeros((len(chars), self.cell_w, self.cell_h), np.uint32)
        for i, ch in enumerate(chars):
            cell = pygame.Surface((self.cell_w, self.cell_h), 0, 32)
            glyph = font.render(ch, True, (255, 255, 255))
            cell.blit(glyph, (0, (self.cell_h - glyph.get_height()) // 2))
            ink = pygame.surfarray.array3d(cell)[:, :, 0] / 255.0
            fill = 0.0 if ch == " " else CELL_FILL
            self.atlas[i] = np.rint(255 * (fill + (1 - fill) * ink)).astype(np.uint32) * 0x010101
        self.ramp_len = np.array([len(r) for r in RAMPS])
        self.ramps = np.zeros((len(RAMPS), self.ramp_len.max()), np.int64)
        for i, ramp in enumerate(RAMPS):
            self.ramps[i, :len(ramp)] = [chars.index(c) for c in ramp]

    def draw(self, seconds: float) -> pygame.Surface:
        color, kind, emit, _, _ = self.scene.render(seconds)
        color = np.clip(color * BRIGHTNESS, 0, 255)
        light = color @ LUMA
        level = np.clip(light / 255.0 * CHAR_GAIN, 0, 0.999)
        char = self.ramps[kind, (level * self.ramp_len[kind]).astype(np.int64)]
        char[light < 7] = self.blank
        pixels = self.atlas[char.T].transpose(0, 2, 1, 3).reshape(self.grid_size)
        pygame.surfarray.blit_array(self.mask, pixels)
        tint = pygame.surfarray.make_surface(color.astype(np.uint8).transpose(1, 0, 2))
        tint = pygame.transform.scale(tint, self.grid_size).convert(self.mask)
        self.mask.blit(tint, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        self.canvas.fill(BACKGROUND)
        self.canvas.blit(self._glow(emit), (0, 0))
        self.canvas.blit(self.mask, (0, 0), special_flags=pygame.BLEND_RGB_MAX)
        self._draw_hud(int((char != self.blank).sum()))
        return self.canvas

    def _glow(self, emit: np.ndarray) -> pygame.Surface:
        emit = emit.astype(np.float32)
        rows, cols = emit.shape[0] // 2 * 2, emit.shape[1] // 2 * 2
        half = emit[:rows, :cols].reshape(rows // 2, 2, cols // 2, 2, 3).mean(axis=(1, 3))
        wide = sum(gain * soft_glow(half, max(1, radius // 2)) for radius, gain in zip(GLOW_RADII[1:], GLOW_GAINS[1:]))
        light = GLOW_GAINS[0] * soft_glow(emit, GLOW_RADII[0])
        light[:rows, :cols] += np.repeat(np.repeat(wide, 2, axis=0), 2, axis=1)
        image = np.clip(rgb(BACKGROUND) + light, 0, 255).astype(np.uint8).transpose(1, 0, 2)
        return pygame.transform.smoothscale(pygame.surfarray.make_surface(image), self.grid_size)

    def _draw_hud(self, letters: int) -> None:
        font, margin = self.hud_font, round(HUD_MARGIN * self.k)
        line = round(font.get_linesize() * 1.25)
        lines = ((USERNAME, HUD_COLOR),
                 (f"letters {letters:,}", HUD_DIM))
        top = self.size[1] - margin - line * len(lines)
        shadow = max(1, round(2 * self.k))
        for i, (s, color) in enumerate(lines):
            self.canvas.blit(font.render(s, True, BACKGROUND), (margin + shadow, top + i * line + shadow))
            self.canvas.blit(font.render(s, True, color), (margin, top + i * line))


class Exporter:
    MODES = {
        "lossless": ("libx264rgb", "rgb24", ["-qp", "0", "-preset", "veryfast"]),
        "social": ("libx264", "yuv420p",
                   ["-crf", "20", "-preset", "medium", "-movflags", "+faststart"]),
    }

    def __init__(self, mode: str):
        import imageio.v2 as imageio
        codec, pixfmt, params = self.MODES[mode]
        self.total = round((INTRO_SECONDS + LOOP_SECONDS) * FPS)
        self.index = 0
        script = Path(__file__).resolve()
        suffix = "" if mode == "social" else f"_{mode}"
        folder = script.parents[1] / VIDEO_FOLDER
        folder.mkdir(exist_ok=True)
        self.path = folder / f"{script.stem}{suffix}.mp4"
        self.temp = self.path.with_suffix(".part.mp4")
        self.writer = imageio.get_writer(str(self.temp), fps=FPS, codec=codec, quality=None,
                                         pixelformat=pixfmt, macro_block_size=2,
                                         ffmpeg_params=params)

    def step(self, painter: Painter) -> bool:
        canvas = painter.draw(self.index / FPS)
        self.writer.append_data(pygame.surfarray.array3d(canvas).swapaxes(0, 1).copy())
        self.index += 1
        if self.index < self.total:
            return False
        self.writer.close()
        self.temp.replace(self.path)
        return True

    def cancel(self) -> None:
        self.writer.close()
        self.temp.unlink(missing_ok=True)


def start_export(mode: str) -> Exporter | None:
    try:
        return Exporter(mode)
    except ImportError:
        print('Video export requires: python -m pip install "imageio[ffmpeg]"')
    except (OSError, RuntimeError) as err:
        print(f"Could not start export: {err}")
    return None


def open_window(width: int, height: int) -> pygame.Surface:
    desk_w, desk_h = pygame.display.get_desktop_sizes()[0]
    fit = min(1.0, desk_w * 0.95 / width, desk_h * 0.88 / height)
    return pygame.display.set_mode((round(width * fit), round(height * fit)), pygame.RESIZABLE)


def fit_size(window: pygame.Surface, width: int, height: int) -> tuple[int, int]:
    w, h = window.get_size()
    fit = min(w / width, h / height)
    return max(160, round(width * fit)), max(284, round(height * fit))


def present(window: pygame.Surface, canvas: pygame.Surface, size: tuple[int, int]) -> None:
    if canvas.get_size() != size:
        canvas = pygame.transform.smoothscale(canvas, size)
    w, h = window.get_size()
    window.fill(BACKGROUND)
    window.blit(canvas, ((w - size[0]) // 2, (h - size[1]) // 2))
    pygame.display.flip()


def run_interactive(width: int, height: int) -> None:
    window = open_window(width, height)
    title = Path(__file__).name
    pygame.display.set_caption(title)
    painter = Painter(*fit_size(window, width, height))
    export_painter: Painter | None = None
    clock = pygame.time.Clock()
    seconds, paused = 0.0, False
    exporter: Exporter | None = None
    clock.tick()

    while True:
        for event in pygame.event.get():
            escape = event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
            if event.type == pygame.QUIT or (escape and exporter is None):
                if exporter:
                    exporter.cancel()
                return
            if event.type != pygame.KEYDOWN:
                continue
            if escape:
                exporter.cancel()
                exporter = None
                pygame.display.set_caption(f"{title} - export canceled")
            elif exporter is None:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    seconds = 0.0
                elif event.key == pygame.K_s:
                    exporter = start_export("social" if event.mod & pygame.KMOD_SHIFT else "lossless")
                    if exporter is None:
                        pygame.display.set_caption(f"{title} - export failed (see terminal)")

        size = fit_size(window, width, height)
        if exporter:
            export_painter = export_painter or Painter(width, height)
            done = exporter.step(export_painter)
            pygame.display.set_caption(f"{title} - export {exporter.index}/{exporter.total}")
            if done:
                print(f"Saved: {exporter.path}")
                pygame.display.set_caption(f"{title} - saved: {exporter.path.name}")
                exporter = None
            present(window, export_painter.canvas, size)
            clock.tick()
            continue

        dt = min(clock.tick(FPS) / 1000.0, 0.1)
        if not paused:
            seconds += dt
        if painter.size != size:
            painter = Painter(*size)
        present(window, painter.draw(seconds), size)


def run_export(width: int, height: int, mode: str) -> None:
    pygame.display.set_mode((1, 1), pygame.HIDDEN)
    exporter = start_export(mode)
    if exporter is None:
        raise SystemExit(1)
    try:
        painter = Painter(width, height)
        while not exporter.step(painter):
            print(f"\rframe {exporter.index}/{exporter.total}", end="", flush=True)
    except BaseException:
        exporter.cancel()
        raise
    print(f"\nSaved: {exporter.path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Glowing Moth Orchid (Phalaenopsis) with realistic anatomy and wind motion")
    parser.add_argument("--scale", type=float, default=VIDEO_SCALE, help="canvas scale (2 = 4K)")
    parser.add_argument("--export", choices=tuple(Exporter.MODES), help="render full loop to video and exit")
    args = parser.parse_args()
    if not 0.2 <= args.scale <= 4.0:
        parser.error("--scale must be between 0.2 and 4")
    width, height = (2 * round(v * args.scale / 2) for v in (WIDTH, HEIGHT))

    os.environ.setdefault("SDL_WINDOWS_DPI_AWARENESS", "permonitorv2")
    pygame.init()
    try:
        if args.export:
            run_export(width, height, args.export)
        else:
            run_interactive(width, height)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
