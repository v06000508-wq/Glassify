import Image from "next/image";
import SplashText from "@/app/[locale]/(composited)/_components/splash-text";
import FooterLink from "@/app/[locale]/(composited)/_components/footer-link";
import Link from "@/app/[locale]/_components/link";
import {SquareArrowUp} from "solar-icon-set";
import {useTranslations} from "next-intl";
import {default as splashes} from "@/data/splashes.json";

export default function Footer() {
    const t = useTranslations("nav");

    return (
        <footer className="flex flex-col gap-16 mt-16 px-8 md:px-16 bg-white dark:bg-night-base pt-4 pb-16">
            <div className="flex flex-col lg:flex-row w-full justify-between items-center gap-8">
                <div className="flex flex-col gap-4 items-center lg:items-start mb-12 md:mb-0">
                    <Image src="/images/glassify-logo.webp" alt="Glassify" width={64} height={64} className="rounded-full object-cover" />
                    <h3 className="font-display font-bold text-4xl md:text-5xl cursor-help w-full max-w-xs text-center lg:text-left">
                        <SplashText splashes={[
                            t("title"),
                            ...splashes.map(s => s.toLowerCase())
                        ]} />
                    </h3>
                    <p className="text-xl text-neutral-800 dark:text-neutral-300 w-full max-w-sm text-center lg:text-left">{t("description")}</p>
                </div>
                <div className="flex flex-col gap-8 lg:gap-4 items-center lg:items-start w-full max-w-xs">
                    <FooterLink
                        href="/legal/privacy"
                    >
                        {t('privacy')}
                    </FooterLink>
                </div>
                <div className="flex flex-col gap-8 lg:gap-4 items-center lg:items-start w-full max-w-xs">
                    <FooterLink
                        href="https://github.com/v06000508-wq/Glassify/tree/main/GlassifyWeb"
                    >
                        {t('source')}
                    </FooterLink>
                </div>
                <Link
                    href="#top"
                    role="button"
                    className="group w-32 h-32 font-bold font-display aspect-square text-4xl overflow-hidden hover:bg-primary-500 flex-col
                        hover:text-primary-50 rounded-full bg-primary-100 dark:bg-night-tint text-primary-500 dark:text-primary-300 dark:hover:bg-primary-500 dark:hover:text-white flex justify-center items-center transition-colors
                        active:bg-primary-400 active:text-primary-50 dark:active:bg-primary-500 dark:active:text-white duration-300 ease-in-out min-w-max min-h-max"
                >
                    <div className="group-hover:-translate-y-32 transition-transform duration-300 ease-in-out">up</div>
                    <div className="translate-y-32 group-hover:-translate-y-5 transition-transform h-0 duration-300 ease-in-out flex items-center">
                        <SquareArrowUp size={60} iconStyle="Bold" />
                    </div>
                </Link>
            </div>
            <div className="flex flex-col lg:flex-row w-full justify-center items-center gap-2 lg:gap-8 text-neutral-800 dark:text-neutral-300">
                <div className="hover:font-semibold transition-all flex gap-1">
                    {t('credits.design') + ' '}
                    <Link href="https://t.me/VladSamsung" className="text-primary-500 dark:text-primary-300" underline>
                        VladSamsung
                    </Link>
                </div>
                <div className="hover:font-semibold transition-all flex gap-1">
                    {t('credits.dev') + ' '}
                    <Link href="https://github.com/exteraSquad" className="text-primary-500 dark:text-primary-300" underline>
                        exteraSquad
                    </Link>
                </div>
            </div>
        </footer>
    )
}
