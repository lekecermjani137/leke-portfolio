import type { ReactNode } from "react";
import type { Viewport } from "next";
import RootShell from "@/components/RootShell";

export const viewport: Viewport = { width: "device-width", initialScale: 1, viewportFit: "cover", themeColor: "#001B08" };

export default function Layout({ children }: { children: ReactNode }) {
  return <RootShell lang="en">{children}</RootShell>;
}
