export default function Logo({ height = 36 }: { height?: number }) {
  return (
    <span className="logo" style={{ height }}>
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src="/ielts-logo.png" alt="IELTS" height={height} width={(height * 3840) / 1445} />
      <span className="logo-t">Spelling Practice</span>
    </span>
  );
}
