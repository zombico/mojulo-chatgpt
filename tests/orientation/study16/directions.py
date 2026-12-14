"""Probe a standalone courier HTML with a north-up camera and clear spawn."""
import os
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

POSITION = """() => window.__mojCtrl.world.entities
    .find(e => e.pilotable).transform.pos.slice(0, 2)"""
HOLD = """() => new Promise(resolve => {
    let n = 12
    function tick() {
        if (--n) requestAnimationFrame(tick)
        else resolve(true)
    }
    tick()
})"""


def check(browser, path):
    page = browser.new_page(viewport=dict(width=800, height=500))
    try:
        page.goto(path.resolve().as_uri())
        play = page.get_by_role('button', name='play', exact=True)
        (play if play.count() else page.locator('button:visible').first).click()
        battle = page.get_by_role('button', name='start battle', exact=True)
        if battle.count():
            battle.click()
        frame = page.frames[-1]
        frame.wait_for_function('window.__mojCtrl?.world?.entities?.some(e=>e.pilotable)')
        frame.locator('canvas').first.click()
        page.wait_for_timeout(1300)
        for key, axis, sign in [('d', 0, 1), ('w', 1, 1),
                                ('ArrowLeft', 0, -1), ('ArrowDown', 1, -1)]:
            start = frame.evaluate(POSITION)
            page.keyboard.down(key)
            frame.evaluate(HOLD)
            page.keyboard.up(key)
            page.wait_for_timeout(850)
            end = frame.evaluate(POSITION)
            delta = [round(y - x, 3) for x, y in zip(start, end)]
            print(path.name, key, delta, flush=True)
            if sign * delta[axis] <= max(0.1, abs(delta[1 - axis])):
                raise AssertionError((key, start, end))
    finally:
        page.close()


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('Provide one or more standalone courier HTML paths')
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM'), args=[
            '--enable-unsafe-swiftshader', '--use-gl=angle', '--use-angle=swiftshader'])
        for filename in sys.argv[1:]:
            check(browser, Path(filename))
        browser.close()
