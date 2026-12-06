/* The checklist slides: a click on a box ticks the row off (and back on).
   Ticks are remembered in this browser, so students can come back to the list later. */

// One list per presentation ("/presentation/<name>"), whichever slide link opened it.
const CHECKLIST_KEY = "checklist:" + location.pathname.split("/").slice(0, 3).join("/");

function loadTicks() {
    try {
        return JSON.parse(localStorage.getItem(CHECKLIST_KEY)) || {};
    } catch {
        return {};
    }
}

function saveTicks(ticks) {
    try {
        localStorage.setItem(CHECKLIST_KEY, JSON.stringify(ticks));
    } catch {
        /* Private mode or storage full: ticking still works, it is just not remembered. */
    }
}

const ticks = loadTicks();

document.querySelectorAll("[data-check]").forEach((box) => {
    // The row's text is the key: it stays the same whatever track is shown.
    const row = box.closest("li");
    const key = (row ? row.textContent : "").trim();

    if (ticks[key]) {
        box.setAttribute("aria-pressed", "true");
    }

    box.addEventListener("click", () => {
        const done = box.getAttribute("aria-pressed") !== "true";
        box.setAttribute("aria-pressed", String(done));
        if (done) {
            ticks[key] = true;
        } else {
            delete ticks[key];
        }
        saveTicks(ticks);
    });
});
