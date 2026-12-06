/* Reading mode: show the slides for everyone and for the student's path.
   The other path's slides come with the page, hidden; the path comes from
   ?track= or the cookie (the saved copy of the site has no server to do it).
   Picking a path ("Избирам Python") switches the slides without a reload. */

document.addEventListener("DOMContentLoaded", () => {
    const reading = document.querySelector("[data-reading]");
    if (!reading) return;

    function showTrack(track) {
        reading.dataset.track = track;
        reading.querySelectorAll("[data-track]").forEach((element) => {
            element.hidden = !["all", track].includes(element.dataset.track);
        });
    }

    showTrack(currentTrack());

    reading.querySelectorAll("[data-track-pick]").forEach((link) => {
        link.addEventListener("click", (event) => {
            event.preventDefault();
            const track = link.dataset.trackPick;
            saveCookie("track", track);
            showTrack(track);
        });
    });
});
