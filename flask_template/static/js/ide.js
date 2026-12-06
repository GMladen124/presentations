/* The VS Code picture on a slide: the numbered parts light up one after
   another (the same number in the list lights up too). Pointing at a line
   of the list lights up its part and pauses the loop. */

const IDE = "[data-ide]";
const IDE_STEP_MS = 2400; // how long each part stays lit

function setupIde(figure) {
    const items = [...figure.querySelectorAll("[data-ide-spots] li")];
    const areas = items.map((item) =>
        figure.querySelector(`[data-ide-window] [data-area="${item.dataset.area}"]`)
    );
    let current = -1;
    let timer = null;

    function light(index) {
        current = index;
        items.forEach((item, i) => item.classList.toggle("is-active", i === index));
        areas.forEach((area, i) => area && area.classList.toggle("is-active", i === index));
    }

    function stop() {
        clearInterval(timer);
        timer = null;
    }

    function play(animate) {
        stop();
        light(-1);
        if (!animate || items.length === 0) return;
        figure.classList.add("is-live");
        light(0);
        timer = setInterval(() => light((current + 1) % items.length), IDE_STEP_MS);
    }

    items.forEach((item, index) => {
        item.addEventListener("mouseenter", () => {
            stop();
            light(index);
        });
    });

    return { play, stop };
}

document.addEventListener("DOMContentLoaded", () => {
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const figures = new Map();
    document.querySelectorAll(IDE).forEach((figure) => {
        figures.set(figure, setupIde(figure));
    });
    if (figures.size === 0) return;

    // Only the picture on the slide that is on screen plays.
    function playIn(slide) {
        figures.forEach((ide, figure) => {
            if (slide && slide.contains(figure)) {
                ide.play(!reduceMotion);
            } else {
                ide.stop();
            }
        });
    }

    document.addEventListener("deck:show", (event) => playIn(event.detail.slide));
    playIn(document.querySelector("[data-slide]:not([hidden])"));
});
