import type { Metadata } from "next";

export const metadata: Metadata = { title: "Terms of use" };

export default function Page() {
  return (
    <div className="wrap narrow-lg prose">
      <h1>Terms of use</h1>
      <p>By using IELTS Spell you agree to these terms.</p>
      <h2>Use of the site</h2>
      <p>The site is free for personal study. Do not copy, resell or republish our videos, audio or text without permission, and do not try to disrupt the service.</p>
      <h2>No guarantee</h2>
      <p>We work hard to keep the content correct but we cannot promise a particular IELTS score. The content is provided as is, without warranty.</p>
      <h2>Trademarks</h2>
      <p>IELTS is a trademark of its owners. This site is independent and is not affiliated with or endorsed by them.</p>
      <h2>Advertising and links</h2>
      <p>The site may show ads from third parties. We are not responsible for the content of external sites.</p>
      <h2>Changes</h2>
      <p>We may update these terms. Continued use of the site means you accept the new terms.</p>
    </div>
  );
}
