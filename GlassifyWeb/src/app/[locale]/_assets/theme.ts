export const themeStorageKey = "glassify-theme";
export const themeMediaQuery = "(prefers-color-scheme: dark)";

// Apply the preference before the page paints, including on a direct visit.
export const initializeTheme = `
(function () {
    var root = document.documentElement;
    var preference;
    try {
        preference = localStorage.getItem(${JSON.stringify(themeStorageKey)});
    } catch {}
    if (preference === "dark" || preference === "light") {
        root.dataset.themePreference = preference;
    }
    root.classList.toggle("dark", root.dataset.themePreference
        ? preference === "dark"
        : window.matchMedia(${JSON.stringify(themeMediaQuery)}).matches);
})();
`;
