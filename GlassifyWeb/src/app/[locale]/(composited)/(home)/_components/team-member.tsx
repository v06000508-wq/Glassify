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
        <a
            href={href}
            target="_blank"
            rel="noopener noreferrer"
            aria-label={`${buttonText}: ${name}`}
            className="group relative flex flex-col items-center text-center min-w-0 w-full max-w-sm
            sm:w-[calc(50%_-_0.75rem)] lg:w-[calc(33.333333%_-_1rem)]
            min-h-[20rem] p-6 md:p-8 rounded-4xl border-2 border-neutral-200 bg-white
            cursor-pointer transition-colors duration-200 hover:border-primary-500 focus-visible:border-primary-500
            focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-primary-500"
        >
            <Image
                src={img}
                alt={name}
                width={150}
                height={150}
                className="w-28 h-28 md:w-32 md:h-32 rounded-full object-cover shrink-0 mb-5"
            />
            <h3 className="font-display font-bold text-2xl md:text-3xl break-words max-w-full">{name}</h3>
            <p className="text-lg md:text-xl text-neutral-800 leading-snug mt-2 mb-6 min-h-[3.5rem] flex items-start justify-center">
                {role}
            </p>
            <span className="mt-auto flex items-center justify-center w-full min-h-[48px] px-4 py-3
                rounded-xl bg-primary-500 text-white text-lg font-medium transition-colors
                group-hover:bg-primary-600 group-focus-visible:bg-primary-600 group-active:bg-primary-400">
                {buttonText}
            </span>
        </a>
    )
}
