#!/usr/bin/env python3
"""Bake a pinned banner in moving air. Run with NumPy, SciPy and Pillow.

The SVG filter reads the baked sampling offsets and lighting from this small PNG.
The photographic print stays in a separate file shared by the two directions.
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

ASSETS = Path(__file__).resolve().parents[1] / 'docs/assets/images/index'
PERIOD, FPS, HZ = 4, 20, 120
COLS, ROWS, HEIGHT = 33, 9, .27
X, Y = np.meshgrid(np.linspace(0, 1, COLS), np.linspace(-.5, .5, ROWS))


def simulate():
    """Damped membrane under streamwise tension with a fixed spar and three free edges."""
    z = np.zeros_like(X)
    velocity = np.zeros_like(z)
    poses = []
    # Gusts convect down the cloth. The stronger long wave carries smaller folds
    # and the narrow free selvage flutters more readily than the printed field.
    air = (0.22 + 0.78 * X**.65) * (1 + .09 * Y)
    hem = np.clip((X - .82) / .18, 0, 1)**2
    for step in range(5 * PERIOD * HZ + 1):
        phase = 2 * np.pi * (step % (PERIOD * HZ)) / (PERIOD * HZ)
        gust = (1 + .24 * np.sin(phase)) * np.sin(3*phase - 7.9*X + .48*Y)
        gust += .64 * np.sin(5*phase - 13.0*X - 1.1*Y + .9)
        gust += .50 * np.sin(7*phase - 19.4*X + 1.3*Y - .7)
        gust += .85 * hem * np.sin(11*phase - 27.0*X - Y)
        if step >= 4 * PERIOD * HZ and step % (HZ // FPS) == 0:
            poses.append(z.copy())
        # A centered spatial stencil and semi-implicit Euler time integration.
        pad = np.pad(z, 1, mode='edge')
        dxx = (pad[1:-1, 2:] + pad[1:-1, :-2] - 2*z) * (COLS-1)**2
        dyy = (pad[2:, 1:-1] + pad[:-2, 1:-1] - 2*z) * ((ROWS-1)/HEIGHT)**2
        velocity += ((.59**2 - .16*X)*dxx + .20**2*dyy
                     - 4.6*velocity - 7*z + .68*air*gust) / HZ
        z += velocity / HZ
        z[:, 0] = velocity[:, 0] = 0
    # The sampled frame after the loop must meet the first at the pinned spar
    # and everywhere else, without a visible jump when the image restarts.
    assert np.max(np.abs(poses[0] - poses[-1])) < .00001
    return np.array(poses[:-1])


def projection(z):
    # A fold pointing toward the camera shortens its projected length.
    dz = np.diff(z, axis=1) * (COLS-1)
    stretch = np.sqrt(np.maximum(1 - dz**2, .64))
    dx = np.pad(np.cumsum((stretch-1)/(COLS-1), axis=1), ((0, 0),(1, 0))) + .12*z
    dy = .15*z
    # The parked foreground subjects cast shadows to the left. Use one sun
    # above and to camera-right for both faces, reversing the screen-space
    # horizontal normal when the return pass mirrors the artwork.
    slope_x = np.gradient(z, axis=1) * (COLS-1)
    slope_y = np.gradient(z, axis=0) * (ROWS-1)/HEIGHT
    normal_length = np.sqrt(1 + slope_x**2 + slope_y**2)
    gains = []
    for direction in (1, -1):
        incidence = (-direction*.65*slope_x + .70*slope_y + .30)/normal_length
        gains.append(np.clip(.30*(incidence - .30), -.074, .074))
    return dx, dy, gains


def bake(output):
    # Each 96 × 40 face has four extra units above and below the 96 × 32 print.
    # The solver uses the unpadded photo coordinates, including both selvages.
    w, h = 48, 20
    yy, xx = np.mgrid[:h, :w] + .5
    xx, yy = xx/w, (yy*2 - 4)/32

    def sample(field, x, y):
        u = (x - .065) / .882
        v = (y - (.12+.22*u)) / (.79-.16*u)
        return map_coordinates(field, [np.clip(v,0,1)*(ROWS-1), np.clip(u,0,1)*(COLS-1)], order=1)

    tiles = []
    for z in simulate():
        dx, dy, gains = projection(z)
        sx, sy = xx, yy
        for _ in range(3):  # Invert mesh projection for the SVG displacement sampler.
            sx, sy = xx - .882*sample(dx, sx, sy), yy - 3*.882*sample(dy, sx, sy)
        # Filter scale is 8 SVG units. RGB must be decoded as sRGB channel data.
        r = .5 + (sx-xx)*96/8
        g = .5 + (sy-yy)*32/8
        assert np.min([r,g]) >= 0 and np.max([r,g]) <= 1, 'Displacement out of range'
        faces = []
        for gain in gains:
            brightness = (.5 + sample(gain, sx, sy)/.148).clip(0, 1)
            faces.append(np.uint8(np.round(np.stack((r, g, brightness), -1)*255)))
        tiles.append(np.hstack(faces))
    Image.fromarray(np.vstack(tiles)).save(output, optimize=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--output', type=Path, default=ASSETS/'tow-flow.png')
    bake(cli.parse_args().output)
