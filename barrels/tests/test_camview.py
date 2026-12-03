"""camview.BarrelOverlay: the boxes shown in the camera viewer are steadied by the tracker (2026-12-02)."""
import time

import numpy as np

from barrels import camview
from barrels.detect_types import Barrel

A = Barrel(color=1, bbox=(100, 100, 150, 160), confidence=1.0)


class FakeRobot:
    def __init__(self):
        self.camera_image = None                 # no frame until the test sends one
        self.frame_count = 0


class FakeHook:
    """Answers from a script, one entry per frame."""
    def __init__(self, answers):
        self.answers = list(answers)
        self.calls = 0

    def on_image(self, image, hints=()):
        a = self.answers[min(self.calls, len(self.answers) - 1)]
        self.calls += 1
        return a


def run(answers):
    robot, hook = FakeRobot(), FakeHook(answers)
    ov = camview.BarrelOverlay(robot, hook)
    shown = []
    ov.start()
    for i in range(len(answers)):
        robot.camera_image = np.zeros((480, 640, 3), np.uint8)
        robot.frame_count = i + 1
        t = time.time()
        while hook.calls < i + 1 and time.time() - t < 2:
            time.sleep(0.005)
        time.sleep(0.02)
        shown.append(len(ov.barrels))
    ov.stop()
    return shown


def test_one_frame_box_never_shown():
    assert run([[], [A], [], [], []]) == [0, 0, 0, 0, 0]


def test_steady_box_shown_after_three_and_kept_through_one_miss():
    assert run([[A], [A], [A], [], [A]]) == [0, 0, 1, 1, 1]


def test_stop_clears():
    robot = FakeRobot()
    ov = camview.BarrelOverlay(robot, FakeHook([[A]]))
    ov.barrels, ov.raw = [A], [A]
    ov.stop()
    assert ov.barrels == [] and ov.raw == []
