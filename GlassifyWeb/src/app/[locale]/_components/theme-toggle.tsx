"use client";

import {useEffect, useState} from "react";
import {themeMediaQuery, themeStorageKey} from "@/app/[locale]/_assets/theme";

export default function ThemeToggle({label}: {label: string}) {
    const [dark, setDark] = useState<boolean | null>(null);

    useEffect(() => {
        const root = document.documentElement;
        const system = window.matchMedia(themeMediaQuery);

        function followSystem() {
            if (!root.dataset.themePreference) {
                root.classList.toggle("dark", system.matches);
            }
            setDark(root.classList.contains("dark"));
        }

        followSystem();
        system.addEventListener("change", followSystem);
        return () => system.removeEventListener("change", followSystem);
    }, []);

    function toggleTheme() {
        const root = document.documentElement;
        const nextDark = root.classList.toggle("dark");
        const preference = nextDark ? "dark" : "light";
        root.dataset.themePreference = preference;
        setDark(nextDark);
        try {
            localStorage.setItem(themeStorageKey, preference);
        } catch {
            // Keep the selected theme for this page when storage is unavailable.
        }
    }

    return (
        <button
            type="button"
            aria-label={label}
            aria-pressed={dark ?? false}
            disabled={dark === null}
            title={label}
            onClick={toggleTheme}
            className="relative inline-grid h-11 w-11 shrink-0 place-items-center rounded-lg transition-colors
            hover:text-primary-500 dark:hover:text-primary-300 focus-visible:text-primary-500 dark:focus-visible:text-primary-300
            focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2
            after:absolute after:bottom-1 after:h-1 after:w-5 after:scale-x-0 after:rounded-full after:bg-current
            motion-safe:after:transition-transform hover:after:scale-x-100"
        >
            <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
                strokeLinecap="round" strokeLinejoin="round" className="h-6 w-6 dark:hidden">
                <path d="M20.5 15A8.5 8.5 0 0 1 9 3.5 8.5 8.5 0 1 0 20.5 15Z" />
            </svg>
            <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
                strokeLinecap="round" className="hidden h-6 w-6 dark:block">
                <circle cx="12" cy="12" r="4" />
                <path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5" />
            </svg>
        </button>
    );
}
