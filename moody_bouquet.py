# Roses and Scabiosa Bouquet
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
BACKGROUND = (4, 1, 3)
SEED = 127
VIEW_WIDTH = 1.0

STEM_TIMES = (0.0, 1.4)
LEAF_TIMES = (0.5, 1.7)
FIBER_TIMES = ((0.0, 1.2), (0.9, 1.7))
SMOKE_TIMES = (0.3, 1.2, 1.0)
SPARKLE_TIMES = (2.8, 3.8)
FILL_HEAD = 1.4

# Deep Red Black-Baccara Velvet Roses: (x, y, z, axis, size, spin_deg, (t0, t1))
ROSES = (
    (0.51, 0.78, 0.04, (0.02, 0.26, 0.96), 0.28, 12.0, (1.1, 3.1)),
    (0.28, 1.04, 0.05, (-0.30, 0.22, 0.93), 0.25, 28.0, (1.3, 3.3)),
    (0.72, 1.06, 0.05, (0.30, 0.22, 0.93), 0.25, -24.0, (1.5, 3.4)),
)

# Pincushion Scabiosa blooms: (x, y, z, axis, size, spin_deg, (t0, t1))
SCABIOSAS = (
    (0.28, 0.66, 0.02, (-0.28, 0.34, 0.90), 0.21, 14.0, (1.4, 3.2)),
    (0.74, 0.70, 0.02, (0.28, 0.32, 0.90), 0.20, -16.0, (1.6, 3.4)),
    (0.49, 1.22, 0.06, (-0.06, 0.16, 0.98), 0.21, 8.0, (1.7, 3.5)),
)

STEMS = (
    (((0.51, 0.80), (0.52, 1.16), (0.52, 1.52), (0.52, 1.86)), 0.010),
    (((0.28, 1.06), (0.38, 1.34), (0.46, 1.60), (0.51, 1.86)), 0.009),
    (((0.72, 1.08), (0.64, 1.36), (0.57, 1.60), (0.53, 1.86)), 0.009),
    (((0.28, 0.68), (0.36, 1.08), (0.44, 1.48), (0.51, 1.86)), 0.0075),
    (((0.74, 0.72), (0.66, 1.10), (0.59, 1.50), (0.53, 1.86)), 0.0075),
    (((0.49, 1.24), (0.50, 1.46), (0.51, 1.66), (0.52, 1.86)), 0.0080),
)
STEM_DEPTH = -0.04

DARK_EUCALYPTUS = (
    (((0.50, 1.62), (0.30, 1.42), (0.15, 1.14), (0.07, 0.76)), 0.02, 8),
    (((0.53, 1.62), (0.72, 1.42), (0.86, 1.14), (0.94, 0.78)), 0.02, 8),
    (((0.51, 1.72), (0.32, 1.62), (0.18, 1.52), (0.07, 1.42)), 0.03, 6),
    (((0.53, 1.72), (0.72, 1.62), (0.86, 1.52), (0.95, 1.42)), 0.03, 6),
)

FIBERS = 95
FIBER_ROOT = (0.52, 1.86)
FIBER_TARGETS = (
    (0.51, 0.78), (0.28, 1.04), (0.72, 1.06), (0.28, 0.66),
    (0.74, 0.70), (0.49, 1.22), (0.08, 0.78), (0.93, 0.80),
)
FIBER_WIDTH = 0.0038

WIND_SWAY, WIND_GUST, WIND_ROLL = 3.8, 1.5, 1.0
BREATH = 0.04
GLOW_BREATH = 0.09
CAUSTIC, CAUSTIC_SHARPNESS = 1.1, 9
SPARKLES = 250
GLITTER = 130
GLITTER_SPREAD = 0.25
SPARK_ARM = 0.68
DETAIL_CELL = 3.4e-5

SMOKE_LIGHT = 380.0
SMOKE_LINES = (4, 11)
SMOKE_SHARPNESS = 10
SMOKE_VEIL, SMOKE_EDGE, SMOKE_WISP, SMOKE_HAZE = 0.45, 0.88, 0.80, 0.03
SMOKE_COVER = (0.18, 0.58)
SMOKE_REACH, SMOKE_AURA, SMOKE_TOP = 0.14, 1.65, 0.34

CHAR_SIZE = 8
MIN_CHAR_SIZE = 7
LINE_HEIGHT = 0.95
BOLD = True
CELL_FILL = 0.45
SMOOTHING = 0.6
BRIGHTNESS = 1.15
CHAR_GAIN = 1.0
EXPOSURE = 1.0
WHITE_POINT = (520.0, 1800.0)
NEON_SHARE = 0.48
GLOW_RADII = (2, 7, 22)
GLOW_GAINS = (0.42, 0.36, 0.22)

# Moody Jewel-Tone Palette: Deep Velvet Crimson + Plum Scabiosa + Smokey Eucalyptus
ROSE_VELVET, ROSE_HEART, ROSE_RIM = (164, 14, 42), (76, 4, 18), (255, 76, 108)
SCAB_PLUM, SCAB_RIM = (142, 34, 118), (236, 128, 224)
CUSHION_DARK, PIN_GLOW = (94, 16, 68), (255, 224, 248)

STEM_COLOR, STEM_LIGHT = (96, 134, 112), 0.40
EUC_DARK, EUC_RIM = (74, 126, 116), (146, 206, 194)
FIBER_COLORS = ((146, 198, 178), (242, 92, 128), (212, 112, 224), (255, 192, 188))
FIBER_CHANCE = (0.30, 0.35, 0.20, 0.15)
FIBER_LIGHT = 1.00

SMOKE_BURGUNDY, SMOKE_PLUM, SMOKE_CREST = (118, 18, 48), (186, 44, 98), (255, 166, 204)
SPARK_COLOR = (255, 236, 244)
NEON_GLOW = (232, 38, 102)
KIND_GLOW = (0.24, 0.68, 0.38, 0.72, 0.68, 0.25, 2.2, 0.60)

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


class VelvetRose:
    """Deep crimson-burgundy Black-Baccara rose with luminous ruby-rimmed spiral petals."""

    GOLDEN_ANGLE = 2.39996323

    def __init__(self, spec, rng, detail: float):
        x, y, z, axis, size, spin, times = spec
        self.center, self.size, self.times = world(x, y, z), size, times
        self.frame = forward_frame(axis, math.radians(spin))
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.2, math.sin(self.offset))
        self.steps = (max(8, round(26 * detail)), max(8, round(20 * detail)))
        count = 24

        parts = [self._petal(k, count, rng) for k in range(count)]
        (self.dir_xy, self.rad, self.cup, self.open_tilt, self.closed_tilt,
         self.delay, self.s, self.color, self.shimmer) = (np.concatenate(p) for p in zip(*parts))

        grid = self.local(1.0).reshape(count, *self.steps, 3)
        self.area = np.concatenate([sheet_area(g).ravel() for g in grid]).astype(np.float32)

    def _petal(self, k: int, count: int, rng):
        t = k / (count - 1)
        s, v = (g.ravel().astype(np.float32) for g in
                np.meshgrid(np.linspace(0, 1, self.steps[0]), np.linspace(-1, 1, self.steps[1]), indexing="ij"))
        a = np.abs(v)
        rad = (0.04 + 0.16 * t) + s * (0.36 + 0.62 * t)
        shape = np.maximum(np.sin(math.pi * (0.08 + 0.92 * s) ** 0.72), 0.0) ** 0.52
        across = v * shape * (0.28 + 0.42 * t)
        # Curled outer petal edges
        curl = 0.04 * np.sin(6.0 * v + 3.0 * s + k) * smoothstep(0.55, 1.0, s)
        cup = (0.12 * (1.0 - v ** 2) + 0.06 * v ** 2) * shape - curl
        angle = k * self.GOLDEN_ANGLE + rng.uniform(-0.08, 0.08)
        ca, sa = math.cos(angle), math.sin(angle)
        dir_xy = np.stack([ca * rad - sa * across, sa * rad + ca * across], 1).astype(np.float32)

        rim = np.maximum(smoothstep(0.84, 1.0, a), smoothstep(0.88, 1.0, s))
        color = mix(rgb(ROSE_HEART), rgb(ROSE_VELVET), 0.25 + 0.70 * t)
        color = mix(color, rgb(ROSE_RIM), rim)
        light = (0.32 + 0.18 * t) + 1.15 * rim
        shimmer = fbm(s * 4.0 + k * 0.7, v * 2.0 + k * 1.1, 3, 140 + k)
        n = len(s)
        return (dir_xy, rad.astype(np.float32), cup.astype(np.float32),
                np.full(n, math.radians(16.0 + 68.0 * (t ** 0.82)), np.float32),
                np.full(n, math.radians(8.0 + 18.0 * t), np.float32),
                np.full(n, 0.25 * (1.0 - t), np.float32), s,
                (color * light[..., None]).astype(np.float32), shimmer.astype(np.float32))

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
        bloom = float(smoothstep(t0 + 0.18 * span, t1, seconds)) * (1 - 0.5 * BREATH * (1 - math.cos(phase + self.offset)))
        glow = 1 + GLOW_BREATH * math.sin(phase + self.offset)
        return fill, bloom, glow

    def placement(self, phase: float, turn: np.ndarray, pivot: np.ndarray):
        nod = rotation(self.nod_axis, math.radians(2.0) * math.sin(phase + 2 * self.offset))
        return self.frame @ nod.T @ turn.T, (self.center - pivot) @ turn.T + pivot


class Scabiosa:
    """Frilled outer-petal collar surrounding a domed pincushion center with glowing stamen pins."""

    def __init__(self, spec, rng, detail: float):
        x, y, z, axis, size, spin, times = spec
        self.center, self.size, self.times = world(x, y, z), size, times
        self.frame = forward_frame(axis, math.radians(spin))
        self.offset = rng.uniform(0, TAU)
        self.nod_axis = (math.cos(self.offset), 0.2, math.sin(self.offset))
        self.steps = (max(10, round(38 * detail)), max(8, round(20 * detail)))
        count = 14

        parts = [self._petal(k, count, rng) for k in range(count)]
        (self.dir_xy, self.rad, self.cup, self.s, self.color, self.shimmer) = (np.concatenate(p) for p in zip(*parts))
        grid = self.local(1.0).reshape(count, *self.steps, 3)
        self.area = np.concatenate([sheet_area(g).ravel() for g in grid]).astype(np.float32)

        # Domed pincushion center + radiating stamen "pins"
        dome = normalize(rng.normal(0, 1, (380, 3)).astype(np.float32))
        dome[:, 2] = np.abs(dome[:, 2]) * 0.75 + 0.10
        dome_pos = dome * np.array([0.34, 0.34, 0.28], np.float32)
        dome_col = np.tile(rgb(CUSHION_DARK), (len(dome_pos), 1))

        pin_lines, pin_heads = [], []
        for _ in range(38):
            d = normalize(np.array([rng.normal(0, 0.65), rng.normal(0, 0.65), rng.uniform(0.35, 1.0)], np.float32))
            p0 = d * np.array([0.28, 0.28, 0.22], np.float32)
            p1 = d * np.array([0.52, 0.52, 0.44], np.float32)
            pts = np.linspace(0, 1, 10, dtype=np.float32)[:, None] * (p1 - p0) + p0
            pos, _, area = tube(pts, 0.010, 6)
            pin_lines.append((pos, area))
            ball = normalize(rng.normal(0, 1, (18, 3)).astype(np.float32))
            pin_heads.append((p1 + ball * 0.025, ball))

        self.line_pos = np.concatenate([p[0] for p in pin_lines]).astype(np.float32)
        line_area = np.concatenate([p[1] for p in pin_lines]).astype(np.float32)
        self.line_color = np.tile(rgb(SCAB_RIM), (len(self.line_pos), 1)) * (2.0 * line_area * self.size ** 2)[:, None]

        head_pos = np.concatenate([h[0] for h in pin_heads]).astype(np.float32)
        head_nrm = np.concatenate([h[1] for h in pin_heads]).astype(np.float32)
        head_col = np.tile(rgb(PIN_GLOW), (len(head_pos), 1))
        self.cushion_pos = np.concatenate([dome_pos, head_pos]).astype(np.float32)
        self.cushion_nrm = np.concatenate([dome, head_nrm]).astype(np.float32)
        self.cushion_color = np.concatenate([dome_col, head_col]).astype(np.float32)

    def _petal(self, k: int, count: int, rng):
        s, v = (g.ravel().astype(np.float32) for g in
                np.meshgrid(np.linspace(0, 1, self.steps[0]), np.linspace(-1, 1, self.steps[1]), indexing="ij"))
        a = np.abs(v)
        # Frilled notched scabiosa ray floret
        scallop = 1.0 - 0.14 * np.cos(math.pi * 3.0 * v) * smoothstep(0.70, 1.0, s)
        rad = (0.30 + 0.68 * s) * scallop
        shape = 0.24 * (0.35 + 0.65 * s)
        across = v * shape
        cup = 0.08 * np.sin(10.0 * v + k) * smoothstep(0.4, 1.0, s)
        angle = TAU * k / count + rng.uniform(-0.06, 0.06)
        ca, sa = math.cos(angle), math.sin(angle)
        dir_xy = np.stack([ca * rad - sa * across, sa * rad + ca * across], 1).astype(np.float32)
        rim = np.maximum(smoothstep(0.84, 1.0, a), smoothstep(0.88, 1.0, s))
        color = mix(rgb(SCAB_PLUM), rgb(SCAB_RIM), rim) * (0.45 + 1.05 * rim)[..., None]
        shimmer = fbm(s * 4.5 + k, v * 2.5, 3, 160 + k)
        return (dir_xy, rad.astype(np.float32), cup.astype(np.float32), s,
                color.astype(np.float32), shimmer.astype(np.float32))

    def local(self, bloom: float) -> np.ndarray:
        tilt = math.radians(24.0 + 62.0 * bloom)
        return np.stack([self.dir_xy[:, 0] * math.sin(tilt), self.dir_xy[:, 1] * math.sin(tilt),
                         self.rad * math.cos(tilt) + self.cup * bloom], 1) * self.size

    def state(self, seconds: float, phase: float):
        t0, t1 = self.times
        span = t1 - t0
        fill = (seconds - t0) / span * 1.25
        bloom = float(smoothstep(t0 + 0.18 * span, t1, seconds)) * (1 - 0.5 * BREATH * (1 - math.cos(phase + self.offset)))
        glow = 1 + GLOW_BREATH * math.sin(phase + self.offset)
        return fill, bloom, glow

    def placement(self, phase: float, turn: np.ndarray, pivot: np.ndarray):
        nod = rotation(self.nod_axis, math.radians(2.4) * math.sin(2 * phase + self.offset))
        return self.frame @ nod.T @ turn.T, (self.center - pivot) @ turn.T + pivot


class Greenery:
    def __init__(self, rng, detail: float):
        self.detail = detail
        parts = [self._stem(path, radius) for path, radius in STEMS]
        for pts, depth, count in DARK_EUCALYPTUS:
            parts += self._eucalyptus(pts, depth, count)
        parts += [self._fiber(i, rng) for i in range(FIBERS)]
        self.pos, self.color, self.area, self.u, self.start, self.length = (
            np.concatenate(p).astype(np.float32) for p in zip(*parts))

    @staticmethod
    def _timed(n, start, length):
        return np.full(n, start, np.float32), np.full(n, length, np.float32)

    def _stem(self, points, radius):
        around = max(8, round(16 * self.detail))
        path = bezier([world(x, y, STEM_DEPTH) for x, y in points], round(180 * self.detail))
        pos, _, area = tube(path, radius, around)
        u = np.repeat(np.linspace(1, 0, len(path)), around)
        color = np.tile(rgb(STEM_COLOR) * STEM_LIGHT, (len(pos), 1))
        return (pos, color, area, u, *self._timed(len(pos), STEM_TIMES[0], STEM_TIMES[1] - STEM_TIMES[0]))

    def _eucalyptus(self, points, depth, count):
        parts = []
        n = round(140 * self.detail)
        path = bezier([world(x, y, depth) for x, y in points], n)
        pos, _, area = tube(path, 0.0052, 8)
        parts.append((pos, np.tile(rgb(STEM_COLOR) * STEM_LIGHT, (len(pos), 1)), area,
                      np.repeat(np.linspace(0, 1, n), 8), *self._timed(len(pos), STEM_TIMES[0], STEM_TIMES[1] - STEM_TIMES[0])))
        nr, na = max(8, round(14 * self.detail)), max(12, round(24 * self.detail))
        r = np.linspace(0.08, 1.0, nr, dtype=np.float32)
        ang = np.linspace(0, TAU, na, dtype=np.float32)
        rr, aa = np.meshgrid(r, ang, indexing="ij")
        for i in range(1, count + 1):
            frac = 0.22 + 0.74 * (i / count)
            idx = min(n - 2, int(frac * (n - 1)))
            base = path[idx]
            tang = normalize(path[idx + 1] - path[max(0, idx - 1)])
            side = normalize(np.cross(tang, (0, 0, 1)))
            for sign in (-1.0, 1.0):
                rad = (0.044 - 0.014 * frac) * rr
                center = base + sign * side * 0.018
                grid = center + (rad * np.cos(aa))[:, :, None] * side + (rad * np.sin(aa))[:, :, None] * tang
                rim = smoothstep(0.74, 1.0, rr)
                col = mix(rgb(EUC_DARK), rgb(EUC_RIM), rim) * (0.48 * (1 + 1.2 * rim))[..., None]
                parts.append((grid.reshape(-1, 3), col.reshape(-1, 3), sheet_area(grid).ravel(),
                              rr.ravel(), *self._timed(nr * na, LEAF_TIMES[0], LEAF_TIMES[1] - LEAF_TIMES[0])))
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
        self.color = mix(rgb(SMOKE_BURGUNDY), rgb(SMOKE_PLUM), smoothstep(0.35, 0.65, tint)) / 255.0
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
        self.roses = [VelvetRose(spec, rng, detail) for spec in ROSES]
        self.scabiosas = [Scabiosa(spec, rng, detail) for spec in SCABIOSAS]
        self.green = Greenery(rng, detail)
        self.pivot = world(*FIBER_ROOT)
        for r in self.roses:
            r.paint = r.color * (r.area / self.cell_area)[:, None]
        for s in self.scabiosas:
            s.paint = s.color * (s.area / self.cell_area)[:, None]
            s.line_paint = s.line_color / self.cell_area
        self.green_paint = self.green.color * (self.green.area / self.cell_area)[:, None]
        sx = (np.arange(self.cols) + 0.5) * self.unit[0]
        sy = (np.arange(self.rows) + 0.5) * self.unit[1]
        x, y = np.meshgrid(0.5 + (sx - 0.5) * VIEW_WIDTH, HALF + (sy - HALF) * VIEW_WIDTH)
        self.smoke = Smoke(x.ravel(), y.ravel(), self._aura())
        self.sparkles = ([(np.flatnonzero(rng.random(SPARKLES) < 0.30),
                           (rng.random(SPARKLES) * len(r.s)).astype(np.int64)) for r in self.roses] +
                         [(np.flatnonzero(rng.random(SPARKLES) < 0.25),
                           (rng.random(SPARKLES) * len(s.s)).astype(np.int64)) for s in self.scabiosas])
        self.spark_rate = rng.integers(1, 4, SPARKLES)
        self.spark_offset = rng.uniform(0, TAU, SPARKLES)
        self.spark_start = rng.uniform(*SPARKLE_TIMES, SPARKLES)
        dust = np.random.default_rng(SEED + 7)
        home = np.array([r.center for r in self.roses] + [s.center for s in self.scabiosas], np.float32)
        self.glitter_pos = home[dust.integers(0, len(home), GLITTER)] + dust.normal(0, GLITTER_SPREAD, (GLITTER, 3)).astype(np.float32) * [1.1, 1.2, 0.3]
        self.glitter_rate = dust.integers(1, 4, GLITTER)
        self.glitter_offset = dust.uniform(0, TAU, GLITTER)
        self.glitter_start = dust.uniform(*SPARKLE_TIMES, GLITTER)

    def _aura(self) -> np.ndarray:
        light = np.zeros(self.count, np.float32)
        for obj in self.roses + self.scabiosas:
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
        sway = math.radians(WIND_SWAY * math.sin(phase) + WIND_GUST * math.sin(2.0 * phase + 0.6))
        turn = rotation((0, 0, 1), math.radians(WIND_ROLL) * math.sin(phase + 1.0)) @ rotation((0, 1, 0), sway)
        self.batch = []
        self._greenery(seconds, turn)
        opaque, sparks = [], []
        for i, r in enumerate(self.roses):
            fill, bloom, glow = r.state(seconds, phase)
            if fill <= 0:
                continue
            matrix, origin = r.placement(phase, turn, self.pivot)
            pos = r.local(bloom) @ matrix + origin
            light = glow * (0.30 + 0.70 * bloom ** 2) * (1 + CAUSTIC * spike(0.5 + 0.5 * np.cos(TAU * 4 * r.shimmer - phase), CAUSTIC_SHARPNESS))
            if fill < 1.6:
                light = light * (smoothstep(r.s, r.s + 0.15, fill) + FILL_HEAD * np.exp(-((fill - r.s - 0.08) / 0.07) ** 2))
            self._splat(pos, r.paint * light[:, None], PETAL_M)
            chosen, index = self.sparkles[i]
            sparks.append((pos[index[chosen]], chosen))

        offset = len(self.roses)
        for i, s in enumerate(self.scabiosas):
            fill, bloom, glow = s.state(seconds, phase)
            if fill <= 0:
                continue
            matrix, origin = s.placement(phase, turn, self.pivot)
            pos = s.local(bloom) @ matrix + origin
            light = glow * (0.30 + 0.70 * bloom ** 2) * (1 + CAUSTIC * spike(0.5 + 0.5 * np.cos(TAU * 4 * s.shimmer - phase), CAUSTIC_SHARPNESS))
            if fill < 1.6:
                light = light * (smoothstep(s.s, s.s + 0.15, fill) + FILL_HEAD * np.exp(-((fill - s.s - 0.08) / 0.07) ** 2))
            self._splat(pos, s.paint * light[:, None], PETAL_M)
            scale = np.float32((0.35 + 0.65 * bloom) * s.size)
            self._splat((s.line_pos * scale) @ matrix + origin, s.line_paint * min(1.0, max(fill - 0.15, 0.0)) * glow, FILAMENT_M)
            if bloom > 0.35:
                opaque.append(self._cushion(s, scale, matrix, origin, float(smoothstep(0.35, 0.80, bloom))))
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

    def _cushion(self, scab: Scabiosa, scale, matrix, origin, fade: float):
        pos = (scab.cushion_pos * scale) @ matrix + origin
        normal = scab.cushion_nrm @ matrix
        cell, ok = self._cells(pos)
        shade = 0.40 + 0.70 * np.clip(normal @ LIGHT_DIR, 0, 1)
        color = np.minimum(scab.cushion_color * shade[:, None], 255)
        order = np.lexsort((pos[ok, 2], cell[ok]))
        cell, color = cell[ok][order], color[ok][order]
        last = np.flatnonzero(np.append(cell[1:] != cell[:-1], True))
        return cell[last], color[last], np.full(len(last), ANTHER_M, np.int64), np.full(len(last), fade * 0.90, np.float32)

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
    parser = argparse.ArgumentParser(description="Moody Jewel-Tone Bouquet: Deep Red Roses, Scabiosa & Dark Eucalyptus")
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
