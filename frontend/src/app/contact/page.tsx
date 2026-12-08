import type { Metadata } from "next";
import { ContactClient } from "./ContactClient";

export const metadata: Metadata = {
  title: "Contact Us & Editorial Desk",
  description:
    "Contact GlobalPulse AI for story leads, factual corrections, press inquiries, advertising, or editorial partnerships.",
  alternates: { canonical: "/contact" },
};

export default function ContactPage() {
  return <ContactClient />;
}
