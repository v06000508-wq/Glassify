import { remark } from 'remark';
import html from 'remark-html';
import policyRu from "@/data/privacy-policy.md";
import policyEn from "@/data/privacy-policy.en.md";
import {getLocale, getTranslations} from "next-intl/server";
import {Database, ShieldUser} from "solar-icon-set";
import logo from "@/app/[locale]/_assets/logos/logo.svg";
import Image from "next/image";
import {Metadata} from "next";
import ThemeToggle from "@/app/[locale]/_components/theme-toggle";

export default async function PrivacyPolicy() {
    const [processedContent, t] = await Promise.all([
        remark().use(html).process(getLocale() === "ru" ? policyRu : policyEn),
        getTranslations("nav"),
    ]);
    const contentHtml = processedContent.toString();

    return (
        <div className="w-full text-center max-w-xl px-2 mx-auto my-16 text-neutral-700 dark:text-neutral-300">
            <aside className="flex items-center justify-center gap-4 text-primary-500 dark:text-primary-300 mb-8">
                <Image src={logo} alt="Glassify" />
                <ShieldUser iconStyle="Bold" color="inherit" size={64} />
                <Database iconStyle="Bold" color="inherit" size={64} />
                <ThemeToggle label={t("darkTheme")} cursorText={t("themeCursor")} />
            </aside>
            <div
                className="prose prose-neutral dark:prose-invert prose-headings:font-bold prose-headings:font-display prose-headings:text-black dark:prose-headings:text-white
                prose-a:text-primary-400 dark:prose-a:text-primary-300 prose-a:underline marker:text-inherit prose-li:text-left"
                dangerouslySetInnerHTML={{ __html: contentHtml }}
            />
        </div>
    )
}

export async function generateMetadata(): Promise<Metadata> {
    return { title: getLocale() === "ru" ? "Приватность и прозрачность" : "Privacy and transparency" };
}