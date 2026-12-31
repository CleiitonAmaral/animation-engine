"""OpenGL context creation with a headless-GPU fallback.

The engine originally called moderngl.create_standalone_context() directly,
which on Linux uses the X11 backend and needs a display. On a headless GPU
machine (e.g. Google Colab with a Tesla T4) there is no display, but the
NVIDIA driver exposes EGL, so backend="egl" gives a real GPU context.

Order: ANIMATION_GL_BACKEND env var if set, then the platform default,
then EGL as fallback. Local behaviour (display or Xvfb) is unchanged.
"""

import os

import moderngl


def create_context(require=330):
    backend = os.environ.get("ANIMATION_GL_BACKEND")
    if backend:
        return moderngl.create_standalone_context(require=require, backend=backend)
    try:
        return moderngl.create_standalone_context(require=require)
    except Exception:
        return moderngl.create_standalone_context(require=require, backend="egl")
