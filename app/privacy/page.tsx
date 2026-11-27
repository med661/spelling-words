import type { Metadata } from "next";

export const metadata: Metadata = { title: "Privacy Policy" };

export default function Page() {
  return (
    <div className="wrap narrow-lg prose">
      <h1>Privacy Policy</h1>
      <p>Last updated: 27 November 2026.</p>
      <p>This policy explains what information IELTS Spell collects and how it is used.</p>
      <h2>Information we collect</h2>
      <p>We do not ask you to create an account. Words you type in the practice boxes stay in your browser and are not sent to us. Our hosting provider and analytics tools may log standard technical data such as IP address, browser type and pages visited.</p>
      <h2>Cookies and advertising</h2>
      <p>Third-party vendors, including Google, use cookies to serve ads based on your previous visits to this and other websites. Google&apos;s use of advertising cookies enables it and its partners to serve ads to you based on your visit to our site and other sites on the Internet.</p>
      <p>You can opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener noreferrer">Google Ads Settings</a>, or <a href="https://www.aboutads.info" rel="noopener noreferrer">www.aboutads.info</a>. Where required by law, we ask for your consent before using non-essential cookies.</p>
      <h2>Children</h2>
      <p>The site is meant for exam candidates and is not directed at children under 13. We do not knowingly collect their personal data.</p>
      <h2>Your rights</h2>
      <p>You may ask what data we hold about you, or ask us to correct or delete it, by using the Contact page.</p>
      <h2>Changes</h2>
      <p>We will post any changes to this policy on this page.</p>
    </div>
  );
}
