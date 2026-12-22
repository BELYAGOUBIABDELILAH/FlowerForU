# Calla, Orchid and Monstera Bouquet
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
BACKGROUND = (2, 3, 5)
SEED = 101
VIEW_WIDTH = 1.0

STEM_TIMES = (0.0, 1.4)
LEAF_TIMES = (0.5, 1.7)
FIBER_TIMES = ((0.0, 1.2), (0.9, 1.7))
SMOKE_TIMES = (0.3, 1.2, 1.0)
SPARKLE_TIMES = (2.8, 3.8)
FILL_HEAD = 1.4

# Sculptural Calla Lilies: (x, y, z, axis, size, spin_deg, (t0, t1))
CALLAS = (
    (0.55, 0.72, 0.02, (0.08, 0.72, 0.69), 0.46, -15.0, (0.9, 2.7)),
    (0.32, 0.94, 0.04, (-0.34, 0.66, 0.67), 0.40, 24.0, (1.2, 3.0)),
    (0.72, 1.06, 0.03, (0.38, 0.58, 0.72), 0.36, -30.0, (1.5, 3.3)),
)

# Arching Moth Orchid cascade across the upper-left / center:
ORCHID_SPIKE = ((0.52, 1.78), (0.44, 1.28), (0.36, 0.78), (0.64, 0.42))
ORCHIDS = (
    (0.58, (-0.09, 0.02), 0.07, (-0.24, 0.22, 0.94), 0.21, -10.0, (1.5, 3.2)),
    (0.74, (0.08, -0.01), 0.06, (0.22, 0.26, 0.94), 0.19, 12.0, (1.8, 3.5)),
    (0.90, (-0.05, -0.02), 0.05, (-0.12, 0.32, 0.94), 0.17, -6.0, (2.1, 3.8)),
)

# Calla stems + orchid spike + Ruscus sprays
STEMS = (
    (((0.55, 0.76), (0.55, 1.12), (0.54, 1.48), (0.53, 1.86)), 0.011),
    (((0.32, 0.97), (0.39, 1.28), (0.46, 1.58), (0.52, 1.86)), 0.010),
    (((0.72, 1.08), (0.66, 1.36), (0.59, 1.62), (0.54, 1.86)), 0.0095),
    (ORCHID_SPIKE, 0.0085),
)
STEM_DEPTH = -0.03

# Monstera fenestrated leaves (center, scale, angle_deg, depth)
MONSTERAS = (
    ((0.24, 1.28, -0.05), 0.34, 145.0),
    ((0.78, 1.34, -0.04), 0.31, 32.0),
)

# Sleek arching Ruscus stems with pointed leaf pairs
RUSCUS_STEMS = (
    (((0.52, 1.82), (0.36, 1.56), (0.20, 1.26), (0.12, 0.96)), 0.02, 7),
    (((0.54, 1.82), (0.70, 1.58), (0.84, 1.30), (0.92, 0.98)), 0.02, 7),
)

FIBERS = 95
FIBER_ROOT = (0.53, 1.86)
FIBER_TARGETS = (
    (0.55, 0.72), (0.32, 0.94), (0.72, 1.06), (0.64, 0.42),
    (0.14, 0.98), (0.90, 1.00), (0.24, 1.28), (0.78, 1.34),
)
FIBER_WIDTH = 0.0038

WIND_SWAY, WIND_GUST, WIND_ROLL = 3.8, 1.4, 1.0
BREATH = 0.04
GLOW_BREATH = 0.08
CAUSTIC, CAUSTIC_SHARPNESS = 1.0, 9
SPARKLES = 240
GLITTER = 120
GLITTER_SPREAD = 0.24
SPARK_ARM = 0.68
DETAIL_CELL = 3.3e-5

SMOKE_LIGHT = 360.0
SMOKE_LINES = (4, 11)
SMOKE_SHARPNESS = 9
SMOKE_VEIL, SMOKE_EDGE, SMOKE_WISP, SMOKE_HAZE = 0.42, 0.85, 0.78, 0.03
SMOKE_COVER = (0.18, 0.58)
SMOKE_REACH, SMOKE_AURA, SMOKE_TOP = 0.14, 1.60, 0.32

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

# Crisp Ivory Calla + Pearl/Magenta Orchid + Deep Emerald Monstera Palette
CALLA_IVORY, CALLA_CREAM = (250, 248, 255), (224, 238, 228)
CALLA_RIM, CALLA_THROAT = (255, 255, 255), (186, 224, 148)
SPADIX_GOLD = (255, 212, 84)

PETAL_PEARL, PETAL_BLUSH = (244, 236, 250), (218, 142, 206)
PETAL_RIM, PETAL_THROAT = (255, 252, 255), (214, 48, 142)
LIP_MAGENTA, LIP_GOLD = (232, 28, 132), (255, 202, 62)
COLUMN_COLOR = (255, 244, 232)

STEM_COLOR, STEM_LIGHT = (124, 188, 128), 0.44
MONSTERA_DARK, MONSTERA_RIM = (64, 152, 114), (162, 236, 188)
RUSCUS_COLOR, RUSCUS_RIM = (88, 168, 124), (184, 242, 198)
FIBER_COLORS = ((162, 224, 178), (240, 228, 255), (255, 164, 216), (255, 224, 156))
FIBER_CHANCE = (0.35, 0.30, 0.20, 0.15)
FIBER_LIGHT = 0.95

SMOKE_TEAL, SMOKE_ORCHID, SMOKE_CREST = (48, 122, 136), (178, 86, 156), (235, 224, 255)
SPARK_COLOR = (255, 250, 255)
NEON_GLOW = (210, 128, 238)
KIND_GLOW = (0.22, 0.62, 0.44, 0.72, 0.58, 0.26, 2.2, 0.60)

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


def upright_frame(axis, spin: float) -> np.ndarray:
    axis = normalize(np.asarray(axis, np.float32))
    side = normalize(np.cross(axis, (0.0, 0.0, 1.0)))
    front = np.cross(side, axis)
    c, s = math.cos(spin), math.sin(spin)
    return np.stack([c * side + s * front, axis, c * front - s * side]).astype(np.float32)


def forward_frame(axis, spin: float) -> np.ndarray:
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


def wind_matrix(phase: float) -> np.ndarray:
    sway = math.radians(WIND_SWAY * math.sin(phase) + WIND_GUST * math.sin(2.0 * phase + 0.6))
    roll = math.radians(WIND_ROLL * math.sin(phase + 1.0))
    return rotation((0, 0, 1), roll) @ rotation((0, 1, 0), sway)


class CallaLily:
    """Sculptural spiral-rolled trumpet spathe with golden central spadix."""

    def __init__(self, spec, rng, detail: float):
        x, y, z, axis, size, spin, times = spec
        self.center, self.size, self.times = world(x, y, z), size, times
        self.frame = upright_frame(axis, math.radians(spin))
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.0, math.sin(self.offset))
        ns, na = max(24, round(110 * detail)), max(24, round(96 * detail))
        s, a = np.meshgrid(np.linspace(0, 1, ns, dtype=np.float32),
                           np.linspace(-0.85 * math.pi, 1.05 * math.pi, na, dtype=np.float32),
                           indexing="ij")
        # Rolled funnel spathe that flares and curves to an elongated pointed tip at a=0
        lip_ext = 0.28 * np.exp(-(a / 0.55) ** 2) * smoothstep(0.45, 1.0, s)
        height = s * (0.85 + lip_ext)
        wrap = 0.08 + 0.16 * s + 0.26 * s ** 2.2 * (0.5 + 0.5 * np.cos(a * 0.85))
        spiral = 0.032 * (a / math.pi) * (1.0 - 0.5 * s)
        r = wrap + spiral
        # Pointed tip curls gracefully outward
        curl_out = 0.14 * smoothstep(0.60, 1.0, s) * np.exp(-(a / 0.65) ** 2)
        grid = np.stack([r * np.sin(a), height, r * np.cos(a) - curl_out], -1)
        self.base_grid = grid.astype(np.float32)
        self.s = s.ravel()
        self.shimmer = fbm(s * 4.5, a * 1.5, 3, 40).ravel().astype(np.float32)

        rim = np.maximum(smoothstep(0.90, 1.0, s), smoothstep(0.88, 1.05, np.abs(a) / math.pi))
        throat = smoothstep(0.28, 0.02, s)
        color = mix(rgb(CALLA_CREAM), rgb(CALLA_IVORY), smoothstep(0.18, 0.75, s))
        color = mix(color, rgb(CALLA_THROAT), 0.75 * throat)
        color = mix(color, rgb(CALLA_RIM), rim)
        light = 0.42 * (0.82 + 0.35 * smoothstep(0.2, 0.9, s)) + 0.85 * rim + 0.28 * throat
        self.color = (color * light[..., None]).reshape(-1, 3).astype(np.float32)
        self.area = sheet_area(grid * self.size).ravel().astype(np.float32)

        # Central golden spadix spike
        sp_path = bezier([
            np.array([0.0, 0.08, 0.0], np.float32),
            np.array([0.0, 0.26, 0.01], np.float32),
            np.array([0.0, 0.46, 0.02], np.float32),
            np.array([0.0, 0.62, 0.00], np.float32),
        ], 32)
        sp_pos, sp_nrm, _ = tube(sp_path, np.linspace(0.032, 0.014, 32), 10)
        self.spadix_pos = (sp_pos * self.size).astype(np.float32)
        self.spadix_nrm = sp_nrm.astype(np.float32)

    def local(self, bloom: float) -> np.ndarray:
        flare = 0.42 + 0.58 * bloom
        pts = self.base_grid.reshape(-1, 3).copy()
        pts[:, 0] *= flare
        pts[:, 2] *= flare
        return pts * self.size

    def state(self, seconds: float, phase: float):
        t0, t1 = self.times
        span = t1 - t0
        fill = (seconds - t0) / span * 1.25
        bloom = float(smoothstep(t0 + 0.20 * span, t1, seconds)) * (1 - 0.5 * BREATH * (1 - math.cos(phase + self.offset)))
        glow = 1 + GLOW_BREATH * math.sin(phase + self.offset)
        return fill, bloom, glow

    def placement(self, phase: float, turn: np.ndarray, pivot: np.ndarray):
        nod = rotation(self.nod_axis, math.radians(1.6) * math.sin(phase + 2 * self.offset))
        return self.frame @ nod.T @ turn.T, (self.center - pivot) @ turn.T + pivot


class MothOrchid:
    PARTS = (
        ("sepal", 90.0, 0.86, 0.34, 72.0, 14.0, 0.10, 0.00),
        ("sepal", -128.0, 0.82, 0.29, 78.0, 14.0, 0.09, 0.04),
        ("sepal", -52.0, 0.82, 0.29, 78.0, 14.0, 0.09, 0.04),
        ("wing", 162.0, 0.94, 0.56, 86.0, 10.0, 0.12, 0.10),
        ("wing", 18.0, 0.94, 0.56, 86.0, 10.0, 0.12, 0.10),
        ("lip", -90.0, 0.54, 0.32, 42.0, 6.0, -0.14, 0.16),
    )

    def __init__(self, spec, rng, detail: float):
        u, offset_xy, z, axis, size, spin, times = spec
        base = bezier_at(ORCHID_SPIKE, u)
        self.center = world(float(base[0]) + offset_xy[0], float(base[1]) + offset_xy[1], z)
        self.size, self.times = size, times
        self.frame = forward_frame(axis, math.radians(spin))
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.3, math.sin(self.offset))
        self.steps = (max(12, round(68 * detail)), max(10, round(26 * detail)))
        parts = [self._part(p, rng) for p in self.PARTS]
        (self.dir_xy, self.rad, self.cup, self.open_tilt, self.closed_tilt,
         self.delay, self.s, self.is_lip, self.color, self.shimmer) = (np.concatenate(x) for x in zip(*parts))
        grid = self.local(1.0).reshape(len(self.PARTS), *self.steps, 3)
        self.area = np.concatenate([sheet_area(g).ravel() for g in grid]).astype(np.float32)

        ball = normalize(rng.normal(0, 1, (260, 3)).astype(np.float32))
        self.col_pos = ball * np.array([0.07, 0.06, 0.10], np.float32) + np.array([0.0, 0.02, 0.08], np.float32)
        self.col_nrm = ball

    def _part(self, part, rng):
        role, angle_deg, length, width, open_tilt, closed_tilt, cup_amt, delay = part
        s, v = (g.ravel().astype(np.float32) for g in
                np.meshgrid(np.linspace(0, 1, self.steps[0]), np.linspace(-1, 1, self.steps[1]), indexing="ij"))
        a = np.abs(v)
        shape = (np.maximum(np.sin(math.pi * (0.04 + 0.96 * s) ** 0.72), 0.0) ** 0.54 if role == "wing"
                 else np.maximum(np.sin(math.pi * (0.06 + 0.94 * s) ** 0.85), 0.0) ** 0.68)
        rad, across = s * length, v * shape * width
        cup = cup_amt * (v ** 2) * shape
        ca, sa = math.cos(math.radians(angle_deg)), math.sin(math.radians(angle_deg))
        dir_xy = np.stack([ca * rad - sa * across, sa * rad + ca * across], 1).astype(np.float32)
        if role == "lip":
            color = mix(rgb(LIP_MAGENTA), rgb(LIP_GOLD), smoothstep(0.45, 0.05, s)) * 1.0
            is_lip = np.ones(len(s), dtype=np.int64)
        else:
            rim = np.maximum(smoothstep(0.90, 1.0, a), smoothstep(0.94, 1.0, s))
            throat = smoothstep(0.30, 0.02, s)
            color = mix(rgb(PETAL_PEARL), rgb(PETAL_BLUSH), 0.45 * smoothstep(0.55, 0.12, s))
            color = mix(color, rgb(PETAL_THROAT), 0.55 * throat)
            color = mix(color, rgb(PETAL_RIM), rim) * (0.42 + 0.85 * rim + 0.45 * throat)[..., None]
            is_lip = np.zeros(len(s), dtype=np.int64)
        shimmer = fbm(s * 4.5, v * 2.5, 3, 70 + int(abs(angle_deg)) % 40)
        n = len(s)
        return (dir_xy, rad.astype(np.float32), cup.astype(np.float32),
                np.full(n, math.radians(open_tilt), np.float32), np.full(n, math.radians(closed_tilt), np.float32),
                np.full(n, delay, np.float32), s, is_lip, color.astype(np.float32), shimmer.astype(np.float32))

    def local(self, bloom: float) -> np.ndarray:
        pb = np.clip((bloom - self.delay) / np.maximum(1.0 - self.delay, 1e-3), 0.0, 1.0)
        pb = pb * pb * (3.0 - 2.0 * pb)
        tilt = self.closed_tilt + (self.open_tilt - self.closed_tilt) * pb
        return np.stack([self.dir_xy[:, 0] * np.sin(tilt), self.dir_xy[:, 1] * np.sin(tilt),
                         self.rad * np.cos(tilt) + self.cup * pb], 1) * self.size

    def state(self, seconds: float, phase: float):
        t0, t1 = self.times
        span = t1 - t0
        fill = (seconds - t0) / span * 1.25
        bloom = float(smoothstep(t0 + 0.20 * span, t1, seconds)) * (1 - 0.5 * BREATH * (1 - math.cos(phase + self.offset)))
        glow = 1 + GLOW_BREATH * math.sin(phase + self.offset)
        return fill, bloom, glow

    def placement(self, phase: float, turn: np.ndarray, pivot: np.ndarray):
        nod = rotation(self.nod_axis, math.radians(2.2) * math.sin(2 * phase + self.offset))
        return self.frame @ nod.T @ turn.T, (self.center - pivot) @ turn.T + pivot


class Greenery:
    def __init__(self, rng, detail: float):
        self.detail = detail
        parts = [self._stem(path, radius) for path, radius in STEMS]
        parts += [self._monstera(*m) for m in MONSTERAS]
        for pts, depth, count in RUSCUS_STEMS:
            parts += self._ruscus(pts, depth, count)
        parts += [self._fiber(i, rng) for i in range(FIBERS)]
        self.pos, self.color, self.area, self.u, self.start, self.length = (
            np.concatenate(p).astype(np.float32) for p in zip(*parts))

    @staticmethod
    def _timed(n, start, length):
        return np.full(n, start, np.float32), np.full(n, length, np.float32)

    def _stem(self, points, radius):
        around = max(8, round(18 * self.detail))
        path = bezier([world(x, y, STEM_DEPTH) for x, y in points], round(200 * self.detail))
        pos, _, area = tube(path, radius, around)
        u = np.repeat(np.linspace(1, 0, len(path)), around)
        color = np.tile(rgb(STEM_COLOR) * STEM_LIGHT, (len(pos), 1))
        return (pos, color, area, u, *self._timed(len(pos), STEM_TIMES[0], STEM_TIMES[1] - STEM_TIMES[0]))

    def _monstera(self, center, scale, angle_deg):
        """Heart-shaped Monstera deliciosa leaf with deep radial fenestration slits."""
        nr, na = max(18, round(46 * self.detail)), max(48, round(140 * self.detail))
        r = np.linspace(0.06, 1.0, nr, dtype=np.float32)
        ang = np.linspace(-math.pi, math.pi, na, dtype=np.float32)
        rr, aa = np.meshgrid(r, ang, indexing="ij")
        # Heart silhouette with 3 deep fenestration notches per side
        heart = 0.78 + 0.28 * np.cos(aa) - 0.16 * np.cos(2 * aa)
        slit = np.zeros_like(aa)
        for slit_ang in (0.65, 1.25, 1.85):
            slit = np.maximum(slit, np.exp(-((np.abs(aa) - slit_ang) / 0.11) ** 2))
        outer = heart * (1.0 - 0.56 * slit)
        rad = scale * rr * outer
        x_l = rad * np.sin(aa)
        y_l = rad * np.cos(aa)
        z_l = 0.04 * (rr ** 2) * np.cos(2 * aa) - 0.015 * rr
        rot = rotation((0, 0, 1), math.radians(angle_deg))
        grid = np.stack([x_l, y_l, z_l], -1) @ rot.T + world(*center)
        rim = smoothstep(0.84, 1.0, rr)
        mid = np.exp(-(aa / 0.14) ** 2)
        color = mix(rgb(MONSTERA_DARK), rgb(MONSTERA_RIM), np.maximum(rim, 0.35 * mid)) * (0.46 * (1 + 1.3 * rim + 0.4 * mid))[..., None]
        return (grid.reshape(-1, 3), color.reshape(-1, 3), sheet_area(grid).ravel(), rr.ravel(),
                *self._timed(nr * na, LEAF_TIMES[0], LEAF_TIMES[1] - LEAF_TIMES[0]))

    def _ruscus(self, points, depth, count):
        parts = []
        n = round(140 * self.detail)
        path = bezier([world(x, y, depth) for x, y in points], n)
        pos, _, area = tube(path, 0.0055, 8)
        u = np.repeat(np.linspace(0, 1, n), 8)
        parts.append((pos, np.tile(rgb(STEM_COLOR) * STEM_LIGHT, (len(pos), 1)), area, u,
                      *self._timed(len(pos), STEM_TIMES[0], STEM_TIMES[1] - STEM_TIMES[0])))
        for i in range(1, count + 1):
            frac = 0.25 + 0.72 * (i / count)
            idx = min(n - 2, int(frac * (n - 1)))
            sign = 1.0 if i % 2 else -1.0
            base = path[idx]
            tang = normalize(path[idx + 1] - path[max(0, idx - 1)])
            side = np.array([-tang[1], tang[0], 0.0], np.float32) * sign
            leaf_dir = normalize(0.6 * tang + 0.8 * side + np.array([0.0, 0.0, 0.15], np.float32))
            ln, lm = max(10, round(24 * self.detail)), max(6, round(10 * self.detail))
            ls = np.linspace(0, 1, ln, dtype=np.float32)
            lv = np.linspace(-1, 1, lm, dtype=np.float32)
            hw = 0.022 * np.maximum(np.sin(math.pi * ls ** 0.75), 0) ** 0.65
            perp = normalize(np.cross(leaf_dir, (0, 0, 1)))
            grid = base + (ls[:, None] * 0.068)[:, None] * leaf_dir + (lv[None, :] * hw[:, None])[:, :, None] * perp
            rim = smoothstep(0.70, 1.0, np.abs(lv))[None].repeat(ln, 0)
            col = mix(rgb(RUSCUS_COLOR), rgb(RUSCUS_RIM), rim) * (0.50 * (1 + 1.2 * rim))[..., None]
            parts.append((grid.reshape(-1, 3), col.reshape(-1, 3), sheet_area(grid).ravel(),
                          np.repeat(ls, lm), *self._timed(ln * lm, LEAF_TIMES[0], LEAF_TIMES[1] - LEAF_TIMES[0])))
        return parts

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
        self.color = mix(rgb(SMOKE_TEAL), rgb(SMOKE_ORCHID), smoothstep(0.35, 0.65, tint)) / 255.0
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
        self.callas = [CallaLily(spec, rng, detail) for spec in CALLAS]
        self.orchids = [MothOrchid(spec, rng, detail) for spec in ORCHIDS]
        self.green = Greenery(rng, detail)
        self.pivot = world(*FIBER_ROOT)
        for c in self.callas:
            c.paint = c.color * (c.area / self.cell_area)[:, None]
        for o in self.orchids:
            o.paint = o.color * (o.area / self.cell_area)[:, None]
        self.green_paint = self.green.color * (self.green.area / self.cell_area)[:, None]
        sx = (np.arange(self.cols) + 0.5) * self.unit[0]
        sy = (np.arange(self.rows) + 0.5) * self.unit[1]
        x, y = np.meshgrid(0.5 + (sx - 0.5) * VIEW_WIDTH, HALF + (sy - HALF) * VIEW_WIDTH)
        self.smoke = Smoke(x.ravel(), y.ravel(), self._aura())

        self.sparkles = ([(np.flatnonzero(rng.random(SPARKLES) < 0.35),
                           (rng.random(SPARKLES) * len(c.s)).astype(np.int64)) for c in self.callas] +
                         [(np.flatnonzero(rng.random(SPARKLES) < 0.25),
                           (rng.random(SPARKLES) * len(o.s)).astype(np.int64)) for o in self.orchids])
        self.spark_rate = rng.integers(1, 4, SPARKLES)
        self.spark_offset = rng.uniform(0, TAU, SPARKLES)
        self.spark_start = rng.uniform(*SPARKLE_TIMES, SPARKLES)
        dust = np.random.default_rng(SEED + 7)
        home = np.array([c.center for c in self.callas] + [o.center for o in self.orchids], np.float32)
        self.glitter_pos = home[dust.integers(0, len(home), GLITTER)] + dust.normal(0, GLITTER_SPREAD, (GLITTER, 3)).astype(np.float32) * [1.1, 1.2, 0.3]
        self.glitter_rate = dust.integers(1, 4, GLITTER)
        self.glitter_offset = dust.uniform(0, TAU, GLITTER)
        self.glitter_start = dust.uniform(*SPARKLE_TIMES, GLITTER)

    def _aura(self) -> np.ndarray:
        light = np.zeros(self.count, np.float32)
        for obj in self.callas + self.orchids:
            cell, ok = self._cells(obj.local(1.0) @ obj.frame + obj.center)
            light += np.bincount(cell[ok], obj.area[ok], self.count)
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
        turn = wind_matrix(phase)
        self.batch = []
        self._greenery(seconds, turn)
        opaque, sparks = [], []
        for i, c in enumerate(self.callas):
            fill, bloom, glow = c.state(seconds, phase)
            if fill <= 0:
                continue
            matrix, origin = c.placement(phase, turn, self.pivot)
            pos = c.local(bloom) @ matrix + origin
            light = glow * (0.32 + 0.68 * bloom ** 2) * (1 + CAUSTIC * spike(0.5 + 0.5 * np.cos(TAU * 4 * c.shimmer - phase), CAUSTIC_SHARPNESS))
            if fill < 1.6:
                light = light * (smoothstep(c.s, c.s + 0.15, fill) + FILL_HEAD * np.exp(-((fill - c.s - 0.08) / 0.07) ** 2))
            self._splat(pos, c.paint * light[:, None], PETAL_M)
            if bloom > 0.35:
                opaque.append(self._spadix(c, matrix, origin, float(smoothstep(0.35, 0.80, bloom))))
            chosen, index = self.sparkles[i]
            sparks.append((pos[index[chosen]], chosen))

        offset = len(self.callas)
        for i, o in enumerate(self.orchids):
            fill, bloom, glow = o.state(seconds, phase)
            if fill <= 0:
                continue
            matrix, origin = o.placement(phase, turn, self.pivot)
            pos = o.local(bloom) @ matrix + origin
            light = glow * (0.32 + 0.68 * bloom ** 2) * (1 + CAUSTIC * spike(0.5 + 0.5 * np.cos(TAU * 4 * o.shimmer - phase), CAUSTIC_SHARPNESS))
            if fill < 1.6:
                light = light * (smoothstep(o.s, o.s + 0.15, fill) + FILL_HEAD * np.exp(-((fill - o.s - 0.08) / 0.07) ** 2))
            petals = o.is_lip == 0
            self._splat(pos[petals], (o.paint * light[:, None])[petals], PETAL_M)
            self._splat(pos[~petals], (o.paint * light[:, None])[~petals], LIP_M)
            if bloom > 0.35:
                opaque.append(self._column(o, matrix, origin, float(smoothstep(0.35, 0.80, bloom))))
            chosen, index = self.sparkles[offset + i]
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
        return color.reshape(self.rows, self.cols, 3), kind.reshape(self.rows, self.cols), emit.reshape(self.rows, self.cols, 3)

    def _greenery(self, seconds: float, turn: np.ndarray) -> None:
        g = self.green
        pos = (g.pos - self.pivot) @ turn.T + self.pivot
        paint = self.green_paint
        if seconds < INTRO_SECONDS:
            front = (seconds - g.start) / g.length * 1.15
            paint = paint * (smoothstep(g.u, g.u + 0.08, front) + 2.0 * FILL_HEAD * np.exp(-((front - g.u - 0.05) / 0.04) ** 2))[:, None]
        self._splat(pos, paint, GREEN_M)

    def _spadix(self, calla: CallaLily, matrix, origin, fade: float):
        pos = calla.spadix_pos @ matrix + origin
        normal = calla.spadix_nrm @ matrix
        cell, ok = self._cells(pos)
        shade = 0.45 + 0.65 * np.clip(normal @ LIGHT_DIR, 0, 1)
        color = np.minimum(rgb(SPADIX_GOLD) * shade[:, None], 255)
        order = np.lexsort((pos[ok, 2], cell[ok]))
        cell, color = cell[ok][order], color[ok][order]
        last = np.flatnonzero(np.append(cell[1:] != cell[:-1], True))
        return cell[last], color[last], np.full(len(last), ANTHER_M, np.int64), np.full(len(last), fade * 0.92, np.float32)

    def _column(self, orchid: MothOrchid, matrix, origin, fade: float):
        pos = (orchid.col_pos * orchid.size) @ matrix + origin
        normal = orchid.col_nrm @ matrix
        cell, ok = self._cells(pos)
        shade = 0.35 + 0.65 * np.clip(normal @ LIGHT_DIR, 0, 1)
        color = rgb(COLUMN_COLOR) * shade[:, None]
        order = np.lexsort((pos[ok, 2], cell[ok]))
        cell, color = cell[ok][order], color[ok][order]
        last = np.flatnonzero(np.append(cell[1:] != cell[:-1], True))
        return cell[last], color[last], np.full(len(last), STIGMA_M, np.int64), np.full(len(last), fade * 0.90, np.float32)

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
        color, kind, emit = self.scene.render(seconds)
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
    parser = argparse.ArgumentParser(description="Modern Sculptural Bouquet: Calla Lilies, Moth Orchids & Monstera/Ruscus")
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
