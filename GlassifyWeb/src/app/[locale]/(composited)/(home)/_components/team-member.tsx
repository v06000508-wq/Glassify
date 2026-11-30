import Link from "@/app/[locale]/_components/link";
import Image from "next/image";

export type TeamMemberProps = {
    href: string;
    name: string;
    role: string;
    img: string;
    buttonText: string;
}

export default function TeamMember({href, name, role, img, buttonText}: TeamMemberProps) {
    return (
        <figure
            className="group border-2 border-neutral-300 dark:border-night-line dark:bg-night-surface rounded-4xl p-4 md:p-8 flex flex-col justify-center duration-300 ease-in-out
            items-center w-72 md:w-96 max-w-full shrink-0 h-96 md:h-[32rem] hover:border-primary-500 dark:hover:border-primary-400 overflow-hidden transition-colors relative isolate"
        >
            <Image
                src="/images/team/background.png"
                alt=""
                className="absolute inset-0 w-full h-full object-cover hue-rotate-[280deg]
                dark:mix-blend-screen dark:[filter:invert(1)_hue-rotate(90deg)] pointer-events-none -z-10 opacity-0 group-hover:opacity-100 group-focus-within:opacity-100 duration-300 ease-in-out"
                width={760}
                height={1014}
                quality={100}
            />
            <div className="w-full flex-1" />
            <Image src={img} alt={name} className="rounded-full aspect-square object-cover shrink-0 mb-6 w-24 md:w-36" width={150} height={150} />
            <h6 className="font-display font-bold text-2xl md:text-3xl text-center break-words max-w-full">{name}</h6>
            <p className="text-xl md:text-2xl text-center">{role}</p>
            <div className="w-full flex-1" />
            <Link
                className="can-hover:translate-y-28 can-hover:opacity-0 can-hover:pointer-events-none group-hover:translate-y-0 group-hover:opacity-100 group-hover:pointer-events-auto group-focus-within:translate-y-0 group-focus-within:opacity-100 group-focus-within:pointer-events-auto transition-[transform,opacity] w-full py-4 md:py-6 text-xl
                md:text-2xl bg-primary-500 text-white rounded-xl active:bg-primary-400 dark:active:bg-primary-500 active:text-white flex justify-center
                items-center duration-300 ease-in-out"
                href={href}
                target="_blank"
                rel="noopener noreferrer"
            >
                {buttonText}
            </Link>
        </figure>
    )
}
