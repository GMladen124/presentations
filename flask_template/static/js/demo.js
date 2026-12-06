/* Demos on the slides: a small screen plays the steps the student should do
   (keys pressed, text typed, a window opening) in a loop, and the matching
   step in the list lights up. Without JavaScript the finished screen shows. */

const DEMO = "[data-demo]";
const HOLD = 2.2; // seconds the finished screen stays before the loop restarts

function typeInto(timeline, element, duration) {
    const text = element.dataset.text;
    const state = { count: 0 };
    timeline.fromTo(
        state,
        { count: 0 },
        {
            count: text.length,
            duration,
            ease: "none",
            onUpdate: () => {
                element.textContent = text.slice(0, Math.round(state.count));
            },
        }
    );
}

function pressKeys(timeline, group) {
    const caps = [...group.querySelectorAll("kbd")];
    timeline.fromTo(
        group,
        { autoAlpha: 0, scale: 0.85 },
        { autoAlpha: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }
    );
    caps.forEach((cap) => {
        timeline.call(() => cap.classList.add("is-down"), null, "+=0.18");
    });
    timeline.to({}, { duration: 0.55 });
    timeline.call(() => caps.forEach((cap) => cap.classList.remove("is-down")));
    timeline.to(group, { autoAlpha: 0, scale: 0.95, duration: 0.25 }, "+=0.1");
}

// Like a real terminal: when the window is full, older lines move up so
// the newest one stays in sight.
function scrollIntoWindow(body, element) {
    const overflow = element.offsetTop + element.offsetHeight - body.clientHeight;
    body.scrollTop = Math.max(0, overflow + 12);
}

function buildTimeline(demo) {
    const screen = demo.querySelector("[data-demo-screen]");
    const items = [...demo.querySelectorAll("[data-demo-steps] li")];
    const part = (index) => screen.querySelector(`[data-step="${index}"]`);
    const typed = [...screen.querySelectorAll("[data-typed]")];
    const windowEl = screen.querySelector("[data-window]");
    const windowBody = screen.querySelector("[data-window-body]");
    const opensLater = windowEl && windowEl.dataset.step !== "";
    const timeline = gsap.timeline({ paused: true, repeat: -1, repeatDelay: HOLD });

    typed.forEach((el) => {
        el.dataset.text = el.dataset.text || el.textContent;
    });

    // Starting point of every loop: empty screen, nothing highlighted.
    const reset = () => {
        items.forEach((item) => item.classList.remove("is-active", "is-done"));
        typed.forEach((el) => {
            el.textContent = "";
        });
        if (windowBody) windowBody.scrollTop = 0;
    };
    timeline.eventCallback("onRepeat", reset);
    timeline.eventCallback("onStart", reset);
    timeline.call(reset);
    timeline.set(screen.querySelectorAll("[data-keys], [data-search]"), { autoAlpha: 0 });
    timeline.set(screen.querySelectorAll("[data-line], [data-output]"), {
        autoAlpha: 0,
    });
    timeline.set(screen.querySelectorAll("[data-out]"), { autoAlpha: 0 });
    if (opensLater) timeline.set(windowEl, { autoAlpha: 0, scale: 0.7 });
    timeline.to({}, { duration: 0.5 });

    items.forEach((item, index) => {
        const kind = item.dataset.kind;
        const el = part(index);
        timeline.call(() => {
            items.forEach((other, i) => {
                other.classList.toggle("is-active", i === index);
                other.classList.toggle("is-done", i < index);
            });
        });

        if (kind === "keys" && el) pressKeys(timeline, el);

        if (kind === "search" && el) {
            timeline.fromTo(
                el,
                { autoAlpha: 0, y: -12 },
                { autoAlpha: 1, y: 0, duration: 0.3, ease: "power3.out" }
            );
            typeInto(timeline, el.querySelector("[data-typed]"), 0.8);
            timeline.to({}, { duration: 0.35 });
        }

        if (kind === "open" && windowEl) {
            timeline.to(screen.querySelectorAll("[data-search]"), {
                autoAlpha: 0,
                duration: 0.2,
            });
            timeline.to(windowEl, {
                autoAlpha: 1,
                scale: 1,
                duration: 0.5,
                ease: "back.out(1.4)",
            });
            timeline.to({}, { duration: 0.4 });
        }

        if (kind === "close" && windowEl) {
            // The window shrinks away and comes back empty at the next "open".
            const earlier = [...screen.querySelectorAll("[data-line], [data-output]")].filter(
                (line) => Number(line.dataset.step) < index
            );
            timeline.to({}, { duration: 0.4 });
            timeline.to(windowEl, {
                autoAlpha: 0,
                scale: 0.7,
                duration: 0.35,
                ease: "power2.in",
            });
            timeline.set(earlier, { autoAlpha: 0 });
            timeline.to({}, { duration: 0.3 });
        }

        if (kind === "type" && el) {
            timeline.set(el, { autoAlpha: 1 });
            timeline.call(() => scrollIntoWindow(windowBody, el));
            typeInto(timeline, el.querySelector("[data-typed]"), 0.9);
            timeline.to({}, { duration: 0.35 });
        }

        if (kind === "output" && el) {
            timeline.set(el, { autoAlpha: 1 });
            el.querySelectorAll("[data-out]").forEach((line) => {
                timeline.to(line, { autoAlpha: 1, duration: 0.15 }, "+=0.35");
                timeline.call(() => scrollIntoWindow(windowBody, line));
            });
            timeline.to({}, { duration: 0.5 });
        }
    });

    timeline.call(() => {
        items.forEach((item) => {
            item.classList.remove("is-active");
            item.classList.add("is-done");
        });
    });
    return timeline;
}

document.addEventListener("DOMContentLoaded", () => {
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion || typeof gsap === "undefined") return;

    const timelines = new Map();
    document.querySelectorAll(DEMO).forEach((demo) => {
        demo.classList.add("is-live");
        timelines.set(demo, buildTimeline(demo));
    });
    if (timelines.size === 0) return;

    // Only the demos on the slide that is on screen play.
    function playIn(slide) {
        timelines.forEach((timeline, demo) => {
            if (slide && slide.contains(demo)) {
                timeline.restart();
            } else {
                timeline.pause(0);
            }
        });
    }

    document.addEventListener("deck:show", (event) => playIn(event.detail.slide));
    playIn(document.querySelector("[data-slide]:not([hidden])"));
});
