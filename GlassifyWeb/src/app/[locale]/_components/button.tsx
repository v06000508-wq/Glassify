import {PropsWithChildren} from "react";

export type ButtonProps = PropsWithChildren<{
    className?: string;
    onClick?: () => void;
    disabled?: boolean;
}>;

export default function Button({className, children, onClick, disabled}: ButtonProps) {
    return (
        <button
            className={`rounded-full font-display font-bold text-2xl text-primary-500 dark:text-primary-300 hover:text-white dark:hover:text-white py-4 px-8
                hover:bg-primary-500 bg-primary-100 dark:bg-night-tint dark:hover:bg-primary-500 active:bg-primary-400 dark:active:bg-primary-500 duration-300 ease-in-out transition-all
                active:text-white dark:active:text-white disabled:opacity-50 disabled:pointer-events-none hover:scale-105 active:scale-95
                ${className || ""}`}
            onClick={onClick}
            disabled={disabled}
        >
            {children}
        </button>
    )
}