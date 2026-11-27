import type { Metadata } from "next";

export const metadata: Metadata = { title: "Contact" };

export default function Page() {
  return (
    <div className="wrap narrow-lg prose">
      <h1>Contact</h1>
      <p>We would like to hear from you: a wrong spelling, a word you want added, or a question about the site.</p>
      <p>Email: <a href="mailto:contact@your-domain.com">contact@your-domain.com</a></p>
      <p>We usually reply within a few working days.</p>
    </div>
  );
}
