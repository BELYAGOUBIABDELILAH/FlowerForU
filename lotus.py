# Lotus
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
BACKGROUND = (2, 4, 6)
SEED = 61
VIEW_WIDTH = 1.0

STEM_TIMES = (0.0, 1.4)
PAD_TIMES = (0.5, 1.7)
FIBER_TIMES = ((0.0, 1.2), (0.9, 1.7))
BUD_TIMES = (1.2, 2.7)
SMOKE_TIMES = (0.3, 1.2, 1.0)
SPARKLE_TIMES = (2.8, 3.8)
FILL_HEAD = 1.4

# (x, y, z, axis, size, spin_deg, (t0, t1))
LOTUSES = (
    (0.51, 0.92, 0.00, (0.02, 0.92, 0.39), 0.56, 12.0, (1.1, 3.3)),
    (0.24, 1.22, 0.05, (-0.18, 0.88, 0.44), 0.32, 28.0, (1.5, 3.5)),
)

# Concentric petal rings: (count, length, width, open_tilt_deg, closed_tilt_deg, delay, cup)
LOTUS_RINGS = (
    (6, 0.80, 0.25, 32.0, 8.0, 0.24, 0.12),   # Inner upright cup
    (8, 0.92, 0.28, 56.0, 12.0, 0.12, 0.14),  # Middle layer
    (10, 1.00, 0.29, 80.0, 16.0, 0.00, 0.12), # Outer spreading petals
)

# Unopened lotus bud
BUD_BASE, BUD_AXIS = (0.76, 1.18, 0.03), (0.14, 0.94, 0.31)
BUD_LENGTH, BUD_RADIUS = 0.34, 0.095

# Stems rising from beneath the water
STEMS = (
    (((0.51, 0.95), (0.52, 1.26), (0.53, 1.56), (0.54, 1.86)), 0.011),
    (((0.24, 1.24), (0.31, 1.44), (0.40, 1.65), (0.48, 1.86)), 0.0085),
    (((0.76, 1.18), (0.72, 1.42), (0.66, 1.64), (0.60, 1.86)), 0.0080),
)
STEM_DEPTH = -0.04

# Broad circular notched lily pads resting on the water plane
PADS = (
    ((0.50, 1.52, -0.03), 0.36, 0.28, 0.12),
    ((0.20, 1.64, 0.02), 0.26, 2.40, 0.14),
    ((0.80, 1.60, 0.01), 0.28, -1.80, 0.13),
)

FIBERS = 90
FIBER_ROOT = (0.54, 1.86)
FIBER_TARGETS = (
    (0.51, 0.92), (0.24, 1.22), (0.76, 1.18), (0.18, 1.56),
    (0.84, 1.54), (0.34, 1.05), (0.70, 1.02), (0.50, 1.38),
)
FIBER_WIDTH = 0.0040

SWAY, ROLL, NOD = 3.2, 0.9, 1.6
BREATH = 0.045
GLOW_BREATH = 0.09
CAUSTIC, CAUSTIC_SHARPNESS = 1.2, 9
SPARKLES = 240
GLITTER = 130
GLITTER_SPREAD = 0.24
SPARK_ARM = 0.70
DETAIL_CELL = 3.2e-5

SMOKE_LIGHT = 370.0
SMOKE_LINES = (4, 11)
SMOKE_SHARPNESS = 9
SMOKE_VEIL, SMOKE_EDGE, SMOKE_WISP, SMOKE_HAZE = 0.44, 0.85, 0.78, 0.03
SMOKE_COVER = (0.18, 0.58)
SMOKE_REACH, SMOKE_AURA, SMOKE_TOP = 0.14, 1.65, 0.32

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
NEON_SHARE = 0.44
GLOW_RADII = (2, 7, 22)
GLOW_GAINS = (0.40, 0.36, 0.24)

# Luminous Cream-Rose Lotus & Teal-Aqua Water Palette
PETAL_CREAM, PETAL_TIP = (255, 240, 246), (242, 96, 168)
PETAL_RIM, PETAL_THROAT = (255, 250, 255), (255, 218, 128)
PETAL_LIGHT, RIM_LIGHT, THROAT_LIGHT = 0.34, 0.90, 0.45
BUD_PINK, BUD_DEEP, BUD_LIGHT = (246, 138, 186), (210, 62, 134), 0.68
STEM_COLOR, STEM_LIGHT = (132, 198, 154), 0.42
PAD_COLOR, PAD_RIM, PAD_LIGHT = (88, 166, 132), (176, 242, 208), 0.48
FIBER_COLORS = ((150, 232, 206), (255, 224, 148), (255, 178, 216), (218, 248, 255))
FIBER_CHANCE = (0.35, 0.30, 0.20, 0.15)
FIBER_LIGHT = 1.00

POD_GOLD, ANTHER_GOLD = (255, 202, 72), (255, 232, 120)
SMOKE_TEAL, SMOKE_ROSE, SMOKE_CREST = (54, 136, 158), (212, 114, 168), (218, 248, 255)
RIPPLE_COLOR = (130, 228, 242)
SPARK_COLOR = (255, 248, 255)
NEON_GLOW = (232, 112, 196)
KIND_GLOW = (0.24, 0.64, 0.42, 0.72, 0.62, 0.25, 2.2, 0.60)

USERNAME = "Belyabdelilah"
HUD_SIZE = 25
HUD_MARGIN = 56
HUD_COLOR = (190, 190, 190)
HUD_DIM = (130, 130, 130)
FONT_NAMES = "consolas,jetbrainsmono,couriernew,dejavusansmono,menlo,monospace"


SMOKE_M, PETAL_M, GREEN_M, FILAMENT_M, ANTHER_M, STIGMA_M, SPARK_M, PISTIL_M = range(8)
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
    axis = normalize(np.asarray(axis, np.float32))
    side = normalize(np.cross(axis, (0.0, 0.0, 1.0)))
    front = np.cross(side, axis)
    c, s = math.cos(spin), math.sin(spin)
    return np.stack([c * side + s * front, axis, c * front - s * side]).astype(np.float32)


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


class Lotus:
    """Concentric multi-layered lotus flower with golden receptacle and stamen crown."""

    def __init__(self, spec, rng, detail: float):
        x, y, z, axis, size, spin, times = spec
        self.center, self.size, self.times = world(x, y, z), size, times
        self.frame = flower_frame(axis, math.radians(spin))
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.0, math.sin(self.offset))
        self.steps = (max(12, round(60 * detail)), max(10, round(24 * detail)))

        parts = []
        for r_idx, (count, length, width, open_deg, closed_deg, delay, cup) in enumerate(LOTUS_RINGS):
            for k in range(count):
                parts.append(self._petal(r_idx, k, count, length, width, open_deg, closed_deg, delay, cup, rng))

        (self.cos_phi, self.sin_phi, self.rad, self.across, self.cup,
         self.open_tilt, self.closed_tilt, self.delay, self.s, self.color, self.shimmer) = (
            np.concatenate(p) for p in zip(*parts))

        total_petals = sum(r[0] for r in LOTUS_RINGS)
        grid = self.local(1.0).reshape(total_petals, *self.steps, 3)
        self.area = np.concatenate([sheet_area(g).ravel() for g in grid]).astype(np.float32)
        self._center_pod(rng)

    def _petal(self, r_idx, k, count, length, width, open_deg, closed_deg, delay, cup_amt, rng):
        s, v = (g.ravel().astype(np.float32) for g in
                np.meshgrid(np.linspace(0, 1, self.steps[0]), np.linspace(-1, 1, self.steps[1]), indexing="ij"))
        a = np.abs(v)
        # Boat-shaped pointed lotus petal
        shape = np.maximum(np.sin(math.pi * (0.04 + 0.96 * s) ** 0.78), 0.0) ** 0.68
        rad = s * length
        across = v * shape * width
        cup = (cup_amt * (1.0 - 0.6 * v ** 2) * np.sin(math.pi * s)) * width / 0.26
        phi = TAU * (k + 0.5 * r_idx) / count + rng.uniform(-0.04, 0.04)

        tip = smoothstep(0.55, 1.0, s)
        throat = smoothstep(0.28, 0.02, s)
        rim = np.maximum(smoothstep(0.88, 1.0, a), smoothstep(0.92, 1.0, s))
        color = mix(rgb(PETAL_CREAM), rgb(PETAL_TIP), 0.85 * tip)
        color = mix(color, rgb(PETAL_THROAT), 0.70 * throat)
        color = mix(color, rgb(PETAL_RIM), rim)
        light = PETAL_LIGHT * (0.82 + 0.35 * smoothstep(0.2, 0.9, a)) + RIM_LIGHT * rim + THROAT_LIGHT * throat
        shimmer = fbm(s * 4.5 + 1.9 * k, v * 2.2 + 3.7 * r_idx, 3, 80 + k)
        n = len(s)
        return (np.full(n, math.cos(phi), np.float32), np.full(n, math.sin(phi), np.float32),
                rad.astype(np.float32), across.astype(np.float32), cup.astype(np.float32),
                np.full(n, math.radians(open_deg), np.float32),
                np.full(n, math.radians(closed_deg), np.float32),
                np.full(n, delay, np.float32), s,
                (color * light[..., None]).astype(np.float32), shimmer.astype(np.float32))

    def _center_pod(self, rng):
        # Golden lotus seed-pod receptacle + ring of short stamens
        pts = normalize(rng.normal(0, 1, (450, 3)).astype(np.float32))
        pts[:, 1] = np.abs(pts[:, 1]) * 0.65 + 0.25
        pod_pos = pts * np.array([0.14, 0.16, 0.14], np.float32)
        pod_col = np.tile(rgb(POD_GOLD), (len(pod_pos), 1))

        ang = rng.uniform(0, TAU, 360).astype(np.float32)
        rad = rng.uniform(0.14, 0.21, 360).astype(np.float32)
        h = rng.uniform(0.10, 0.22, 360).astype(np.float32)
        stam_pos = np.stack([rad * np.cos(ang), h, rad * np.sin(ang)], 1).astype(np.float32)
        stam_nrm = normalize(stam_pos)
        stam_col = np.tile(rgb(ANTHER_GOLD), (len(stam_pos), 1))

        self.pod_pos = np.concatenate([pod_pos, stam_pos]).astype(np.float32)
        self.pod_nrm = np.concatenate([pts, stam_nrm]).astype(np.float32)
        self.pod_color = np.concatenate([pod_col, stam_col]).astype(np.float32)

    def local(self, bloom: float) -> np.ndarray:
        part_bloom = np.clip((bloom - self.delay) / np.maximum(1.0 - self.delay, 1e-3), 0.0, 1.0)
        part_bloom = part_bloom * part_bloom * (3.0 - 2.0 * part_bloom)
        tilt = self.closed_tilt + (self.open_tilt - self.closed_tilt) * part_bloom
        radial = self.rad * np.sin(tilt)
        height = self.rad * np.cos(tilt) + self.cup * part_bloom
        across = self.across * (0.45 + 0.55 * part_bloom)
        return np.stack([radial * self.cos_phi - across * self.sin_phi, height,
                         radial * self.sin_phi + across * self.cos_phi], 1) * self.size

    def state(self, seconds: float, phase: float):
        t0, t1 = self.times
        span = t1 - t0
        fill = (seconds - t0) / span * 1.25
        bloom = float(smoothstep(t0 + 0.18 * span, t1, seconds)) * (1 - 0.5 * BREATH * (1 - math.cos(phase + self.offset)))
        glow = 1 + GLOW_BREATH * math.sin(phase + self.offset)
        return fill, bloom, glow

    def placement(self, phase: float, turn: np.ndarray, pivot: np.ndarray):
        nod = rotation(self.nod_axis, math.radians(NOD) * math.sin(phase + 2 * self.offset))
        return self.frame @ nod.T @ turn.T, (self.center - pivot) @ turn.T + pivot


class Bud:
    def __init__(self, rng, detail: float):
        self.base = world(*BUD_BASE)
        frame = flower_frame(BUD_AXIS, 0.0)
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.0, math.sin(self.offset))
        s, a = np.meshgrid(np.linspace(0, 1, round(90 * detail), dtype=np.float32),
                           np.linspace(0, TAU, round(80 * detail), endpoint=False, dtype=np.float32),
                           indexing="ij")
        lobes = 1 + 0.06 * np.cos(5 * a)
        r = BUD_RADIUS * np.maximum(np.maximum(np.sin(math.pi * s ** 0.75), 0) ** 0.65 * lobes, 0.16 * (1 - s))
        grid = np.stack([r * np.cos(a), s * BUD_LENGTH, r * np.sin(a)], -1) @ frame
        self.pos = grid.reshape(-1, 3).astype(np.float32)
        self.s = s.ravel()
        color = mix(rgb(BUD_PINK), rgb(BUD_DEEP), smoothstep(0.35, 0.95, s))
        color = mix(color, rgb(STEM_COLOR), smoothstep(0.18, 0.02, s))
        self.color = (color * BUD_LIGHT).reshape(-1, 3).astype(np.float32)
        self.area = sheet_area(grid).ravel().astype(np.float32)

    def placement(self, phase: float, turn: np.ndarray, pivot: np.ndarray):
        nod = rotation(self.nod_axis, math.radians(NOD) * math.sin(phase + self.offset))
        return nod.T @ turn.T, (self.base - pivot) @ turn.T + pivot


class Greenery:
    def __init__(self, rng, detail: float):
        self.detail = detail
        parts = [self._stem(path, radius) for path, radius in STEMS]
        parts += [self._pad(*pad) for pad in PADS]
        parts += [self._fiber(i, rng) for i in range(FIBERS)]
        self.pos, self.color, self.area, self.u, self.start, self.length = (
            np.concatenate(p).astype(np.float32) for p in zip(*parts))

    @staticmethod
    def _timed(n, start, length):
        return np.full(n, start, np.float32), np.full(n, length, np.float32)

    def _stem(self, points, radius):
        around = max(8, round(18 * self.detail))
        path = bezier([world(x, y, STEM_DEPTH) for x, y in points], round(180 * self.detail))
        pos, _, area = tube(path, radius, around)
        u = np.repeat(np.linspace(1, 0, len(path)), around)
        color = np.tile(rgb(STEM_COLOR) * STEM_LIGHT, (len(pos), 1))
        return (pos, color, area, u, *self._timed(len(pos), STEM_TIMES[0], STEM_TIMES[1] - STEM_TIMES[0]))

    def _pad(self, center, radius, notch_ang, tilt_y):
        nr, na = max(12, round(32 * self.detail)), max(24, round(72 * self.detail))
        r = np.linspace(0.05, 1.0, nr, dtype=np.float32)
        ang = np.linspace(notch_ang + 0.14, notch_ang + TAU - 0.14, na, dtype=np.float32)
        rr, aa = np.meshgrid(r, ang, indexing="ij")
        rad = radius * rr
        x = rad * np.cos(aa)
        z = rad * np.sin(aa)
        y = tilt_y * rad * np.sin(aa) + 0.015 * np.sin(4 * aa) * rr ** 2
        grid = np.stack([x, y, z], -1) + world(*center)
        rim = smoothstep(0.84, 1.0, rr)
        color = mix(rgb(PAD_COLOR), rgb(PAD_RIM), rim) * (PAD_LIGHT * (0.85 + 0.8 * rim))[..., None]
        u = rr.ravel()
        return (grid.reshape(-1, 3), color.reshape(-1, 3), sheet_area(grid).ravel(), u,
                *self._timed(nr * na, PAD_TIMES[0], PAD_TIMES[1] - PAD_TIMES[0]))

    def _fiber(self, i: int, rng):
        n = round(200 * self.detail)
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
        return (path, color[None] * strength[:, None], seg * FIBER_WIDTH, u, *self._timed(n, start, length))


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
        self.color = mix(rgb(SMOKE_TEAL), rgb(SMOKE_ROSE), smoothstep(0.35, 0.65, tint)) / 255.0
        self.crest = rgb(SMOKE_CREST) / 255.0 - self.color
        self.delay = SMOKE_TIMES[1] * np.clip((HALF * 2 - y) / (HALF * 2), 0, 1)
        # Concentric water ripples near the lily pads
        dist = np.sqrt(((x - 0.50) * 1.0) ** 2 + ((y - 1.56) * 2.6) ** 2)
        self.ripple_dist = dist.astype(np.float32)
        self.ripple_mask = smoothstep(0.55, 0.12, dist) * smoothstep(1.18, 1.42, y)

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
        smoke_rgb = (self.color + self.crest * np.minimum(0.8 * wisp, 0.6)[:, None]) * strength[:, None]
        ripple = spike(0.5 + 0.5 * np.cos(TAU * 5.0 * self.ripple_dist - 2.0 * phase), 8) * self.ripple_mask * smoothstep(0.8, 2.0, seconds)
        return smoke_rgb + (rgb(RIPPLE_COLOR) / 255.0) * (150.0 * ripple)[:, None]


class Scene:
    def __init__(self, width: int, height: int, cell_w: int, cell_h: int):
        self.cols, self.rows = width // cell_w, height // cell_h
        self.count = self.cols * self.rows
        self.unit = (cell_w / width, cell_h / width)
        self.cell_area = self.unit[0] * self.unit[1] * VIEW_WIDTH ** 2
        rng = np.random.default_rng(SEED)
        detail = float(np.clip(math.sqrt(DETAIL_CELL / self.cell_area), 0.45, 1.5))
        self.lotuses = [Lotus(spec, rng, detail) for spec in LOTUSES]
        self.bud = Bud(rng, detail)
        self.green = Greenery(rng, detail)
        self.pivot = world(*FIBER_ROOT)
        for lotus in self.lotuses:
            lotus.paint = lotus.color * (lotus.area / self.cell_area)[:, None]
        self.bud_paint = self.bud.color * (self.bud.area / self.cell_area)[:, None]
        self.green_paint = self.green.color * (self.green.area / self.cell_area)[:, None]
        sx = (np.arange(self.cols) + 0.5) * self.unit[0]
        sy = (np.arange(self.rows) + 0.5) * self.unit[1]
        x, y = np.meshgrid(0.5 + (sx - 0.5) * VIEW_WIDTH, HALF + (sy - HALF) * VIEW_WIDTH)
        self.smoke = Smoke(x.ravel(), y.ravel(), self._aura())
        picks = (rng.random((SPARKLES, len(self.lotuses))) * [len(l.s) for l in self.lotuses]).astype(np.int64)
        self.sparkles = [(np.flatnonzero(rng.random(SPARKLES) < 0.4), picks[:, i]) for i in range(len(self.lotuses))]
        self.spark_rate = rng.integers(1, 4, SPARKLES)
        self.spark_offset = rng.uniform(0, TAU, SPARKLES)
        self.spark_start = rng.uniform(*SPARKLE_TIMES, SPARKLES)
        dust = np.random.default_rng(SEED + 7)
        home = np.array([l.center for l in self.lotuses] + [self.bud.base], np.float32)
        self.glitter_pos = home[dust.integers(0, len(home), GLITTER)] + dust.normal(0, GLITTER_SPREAD, (GLITTER, 3)).astype(np.float32) * [1.1, 1.2, 0.3]
        self.glitter_rate = dust.integers(1, 4, GLITTER)
        self.glitter_offset = dust.uniform(0, TAU, GLITTER)
        self.glitter_start = dust.uniform(*SPARKLE_TIMES, GLITTER)

    def _aura(self) -> np.ndarray:
        light = np.zeros(self.count, np.float32)
        for lotus in self.lotuses:
            cell, ok = self._cells(lotus.local(1.0) @ lotus.frame + lotus.center)
            light += np.bincount(cell[ok], lotus.area[ok], self.count)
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
        turn = rotation((0, 0, 1), math.radians(ROLL) * math.sin(phase + 0.9)) @ rotation((0, 1, 0), math.radians(SWAY) * math.sin(phase))
        self.batch = []
        self._greenery(seconds, turn)
        self._bud(seconds, phase, turn)
        opaque, sparks, blooms, glows = [], [], [], []
        for i, lotus in enumerate(self.lotuses):
            fill, bloom, glow = lotus.state(seconds, phase)
            blooms.append(bloom)
            glows.append(glow * min(1.0, max(fill, 0.0)))
            if fill <= 0:
                continue
            matrix, origin = lotus.placement(phase, turn, self.pivot)
            pos = lotus.local(bloom) @ matrix + origin
            light = glow * (0.30 + 0.70 * bloom ** 2) * (1 + CAUSTIC * spike(0.5 + 0.5 * np.cos(TAU * 4 * lotus.shimmer - phase), CAUSTIC_SHARPNESS))
            if fill < 1.6:
                light = light * (smoothstep(lotus.s, lotus.s + 0.15, fill) + FILL_HEAD * np.exp(-((fill - lotus.s - 0.08) / 0.07) ** 2))
            self._splat(pos, lotus.paint * light[:, None], PETAL_M)
            if bloom > 0.35:
                opaque.append(self._pod(lotus, matrix, origin, float(smoothstep(0.35, 0.85, bloom))))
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

    def _greenery(self, seconds: float, turn: np.ndarray) -> None:
        g = self.green
        pos = (g.pos - self.pivot) @ turn.T + self.pivot
        paint = self.green_paint
        if seconds < INTRO_SECONDS:
            front = (seconds - g.start) / g.length * 1.15
            paint = paint * (smoothstep(g.u, g.u + 0.08, front) + 2.0 * FILL_HEAD * np.exp(-((front - g.u - 0.05) / 0.04) ** 2))[:, None]
        self._splat(pos, paint, GREEN_M)

    def _bud(self, seconds: float, phase: float, turn: np.ndarray) -> None:
        t0, t1 = BUD_TIMES
        fill = (seconds - t0) / (t1 - t0) * 1.2
        if fill <= 0:
            return
        matrix, origin = self.bud.placement(phase, turn, self.pivot)
        paint = self.bud_paint * (1 + GLOW_BREATH * math.sin(phase + self.bud.offset))
        if fill < 1.5:
            paint = paint * (smoothstep(self.bud.s, self.bud.s + 0.12, fill) + FILL_HEAD * np.exp(-((fill - self.bud.s - 0.06) / 0.06) ** 2))[:, None]
        self._splat(self.bud.pos @ matrix + origin, paint, PETAL_M)

    def _pod(self, lotus: Lotus, matrix, origin, fade: float):
        pos = (lotus.pod_pos * lotus.size) @ matrix + origin
        normal = lotus.pod_nrm @ matrix
        cell, ok = self._cells(pos)
        shade = 0.55 + 0.75 * np.clip(normal @ LIGHT_DIR, 0, 1)
        color = np.minimum(lotus.pod_color * shade[:, None], 255)
        order = np.lexsort((pos[ok, 2], cell[ok]))
        cell, color = cell[ok][order], color[ok][order]
        last = np.flatnonzero(np.append(cell[1:] != cell[:-1], True))
        alpha = np.full(len(last), fade * 0.90, np.float32)
        part = np.full(len(last), ANTHER_M, np.int64)
        return cell[last], color[last], part, alpha

    def _sparkle(self, color, kind, sparks, seconds: float, phase: float) -> None:
        for pos, chosen in sparks:
            twinkle = smoothstep(0.6, 1.0, 0.5 + 0.5 * np.sin(self.spark_rate[chosen] * phase + self.spark_offset[chosen]))
            twinkle = twinkle * smoothstep(self.spark_start[chosen], self.spark_start[chosen] + 0.3, seconds)
            self._star(color, kind, pos, twinkle)

    def _glitter(self, color, kind, seconds: float, phase: float) -> None:
        twinkle = smoothstep(0.55, 1.0, 0.5 + 0.5 * np.sin(self.glitter_rate * phase + self.glitter_offset))
        twinkle = twinkle * smoothstep(self.glitter_start, self.glitter_start + 0.3, seconds)
        drift = 0.014 * np.stack([np.sin(phase + self.glitter_offset), np.cos(phase + 2 * self.glitter_offset), 0 * self.glitter_offset], 1)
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
    parser = argparse.ArgumentParser(description="Glowing Lotus & Water Lily with golden pod and water ripples")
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
