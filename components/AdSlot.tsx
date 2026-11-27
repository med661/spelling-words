"use client";

import { useEffect } from "react";

const client = process.env.NEXT_PUBLIC_ADSENSE_CLIENT;

/** Renders nothing until NEXT_PUBLIC_ADSENSE_CLIENT and a slot id are set. */
export default function AdSlot({ slot, format = "auto" }: { slot?: string; format?: string }) {
  useEffect(() => {
    if (!client || !slot) return;
    try {
      ((window as unknown as { adsbygoogle: unknown[] }).adsbygoogle ||= []).push({});
    } catch {}
  }, [slot]);

  if (!client || !slot) return null;
  return (
    <aside className="ad" aria-label="Advertisement">
      <span className="ad-label">Advertisement</span>
      <ins
        className="adsbygoogle"
        style={{ display: "block" }}
        data-ad-client={client}
        data-ad-slot={slot}
        data-ad-format={format}
        data-full-width-responsive="true"
      />
    </aside>
  );
}
