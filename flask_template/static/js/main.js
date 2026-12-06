// Site-wide JavaScript. Loaded on every page by base.html (with `defer`).
// Page-specific scripts go in their own file, e.g. js/<feature>.js.

document.documentElement.classList.add("js");

// The student's path and last slide live in cookies. The browser reads and
// writes them too, because the saved copy of the site (Netlify) has no server.
const TRACKS = ["python", "node"];

function readCookie(name) {
    const found = document.cookie.split("; ").find((part) => part.startsWith(`${name}=`));
    return found ? decodeURIComponent(found.slice(name.length + 1)) : null;
}

function saveCookie(name, value) {
    document.cookie = `${name}=${encodeURIComponent(value)}; path=/; max-age=31536000; SameSite=Lax`;
}

// The path to show: ?track= in the link, then the cookie, else "all".
// A path picked in the link is remembered for next time.
function currentTrack() {
    const picked = new URLSearchParams(location.search).get("track");
    if (TRACKS.includes(picked)) {
        saveCookie("track", picked);
        return picked;
    }
    const saved = readCookie("track");
    return TRACKS.includes(saved) ? saved : "all";
}
