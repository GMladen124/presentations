/* Reading mode: after picking a path ("Избирам Python") the page loads again
   with the new path; this brings the student back to the same slide. */

document.addEventListener("DOMContentLoaded", () => {
    const reading = document.querySelector("[data-reading]");
    if (!reading) return;

    reading.querySelectorAll("[data-track-pick]").forEach((link) => {
        const section = link.closest("section[id]");
        if (section) link.hash = section.id;
    });
});
