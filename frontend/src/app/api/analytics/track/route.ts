import { NextRequest, NextResponse } from "next/server";
import crypto from "crypto";
import { getBackendBaseUrl } from "@/lib/backendUrl";

const NEON_CONNECTION_STRING = process.env.DATABASE_URL || "";

async function queryNeon<T = any>(query: string, params: any[] = []): Promise<T[]> {
  if (!NEON_CONNECTION_STRING) {
    return [];
  }
  try {
    let endpoint = "https://ep-bold-feather-b4sildv7-pooler.c-6.us-east-2.aws.neon.tech/sql";
    const hostMatch = NEON_CONNECTION_STRING.match(/@([^/:]+)/);
    if (hostMatch && hostMatch[1]) {
      endpoint = `https://${hostMatch[1]}/sql`;
    }
    const res = await fetch(endpoint, {
      method: "POST",
      headers: {
        "Neon-Connection-String": NEON_CONNECTION_STRING,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ query, params }),
      next: { revalidate: 0 },
    });
    if (!res.ok) {
      console.warn(`Neon SQL error ${res.status}`);
      return [];
    }
    const data = await res.json();
    return (data.rows || []) as T[];
  } catch (err) {
    console.error("Neon query error:", err);
    return [];
  }
}

export const dynamic = "force-dynamic";

function getCountryName(code: string): string {
  const map: Record<string, string> = {
    US: "United States",
    PK: "Pakistan",
    GB: "United Kingdom",
    CA: "Canada",
    AU: "Australia",
    IN: "India",
    DE: "Germany",
    FR: "France",
    AE: "United Arab Emirates",
    SA: "Saudi Arabia",
  };
  return map[code.toUpperCase()] || code.toUpperCase();
}

function detectReferrerSource(ref: string): string {
  if (!ref) return "Direct / Bio Link";
  const lower = ref.toLowerCase();
  if (lower.includes("tiktok")) return "TikTok";
  if (lower.includes("youtube") || lower.includes("youtu.be")) return "YouTube";
  if (lower.includes("google")) return "Google Search";
  if (lower.includes("twitter") || lower.includes("t.co") || lower.includes("x.com")) return "Twitter / X";
  if (lower.includes("instagram") || lower.includes("facebook") || lower.includes("meta")) return "Meta / Instagram";
  if (lower.includes("linkedin")) return "LinkedIn";
  return "Referral";
}

function esc(val: any): string {
  if (val === null || val === undefined) return "NULL";
  const s = String(val).replace(/'/g, "''");
  return `'${s}'`;
}

const GEO_CACHE = new Map<string, { cc: string; exp: number }>();
const GEO_TTL_MS = 24 * 60 * 60 * 1000;

function isPublicIp(ip: string): boolean {
  if (!ip || ip === "127.0.0.1" || ip === "::1" || ip === "unknown") return false;
  if (ip.startsWith("10.") || ip.startsWith("192.168.") || ip.startsWith("fc") || ip.startsWith("fd")) return false;
  if (/^172\.(1[6-9]|2\d|3[01])\./.test(ip)) return false;
  return true;
}

async function resolveCountryCode(request: NextRequest, clientIp: string): Promise<string> {
  const headerCc = (
    request.headers.get("cf-ipcountry") ||
    request.headers.get("x-vercel-ip-country") ||
    request.headers.get("x-country-code") ||
    ""
  )
    .trim()
    .toUpperCase();
  if (headerCc && headerCc !== "XX" && headerCc !== "T1" && headerCc.length === 2) {
    return headerCc;
  }

  if (!isPublicIp(clientIp)) {
    return "XX";
  }

  const now = Date.now();
  const cached = GEO_CACHE.get(clientIp);
  if (cached && cached.exp > now) {
    return cached.cc;
  }

  try {
    const res = await fetch(`https://api.country.is/${encodeURIComponent(clientIp)}`, {
      signal: AbortSignal.timeout(1200),
      cache: "no-store",
    });
    if (res.ok) {
      const data = await res.json();
      const cc = typeof data?.country === "string" ? data.country.trim().toUpperCase() : "";
      if (cc && cc.length === 2) {
        if (GEO_CACHE.size >= 5000) {
          GEO_CACHE.clear();
        }
        GEO_CACHE.set(clientIp, { cc, exp: now + GEO_TTL_MS });
        return cc;
      }
    }
  } catch {
    // Timeout or network error; fall through to unknown
  }

  return "XX";
}

export async function POST(request: NextRequest) {
  try {
    const body = await request.json().catch(() => ({}));
    const path = body.path || "/";
    const articleSlug = body.article_slug || null;
    const referrer = body.referrer || "";
    const device = body.device || "Desktop";
    const browser = body.browser || "Chrome";

    // Detect real client IP and country
    const rawIp = request.headers.get("x-forwarded-for") || request.headers.get("x-real-ip") || "127.0.0.1";
    const clientIp = rawIp.split(",")[0].trim().replace(/^::ffff:/, "");
    const countryCode = await resolveCountryCode(request, clientIp);
    const city = request.headers.get("x-vercel-ip-city") || null;

    // Forward directly to Oracle Cloud VM backend API
    try {
      const backendUrl = getBackendBaseUrl();
      await fetch(`${backendUrl}/api/analytics/track`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "x-forwarded-for": clientIp,
          "x-country-code": countryCode,
          "x-vercel-ip-country": countryCode,
          "x-vercel-ip-city": city || "",
        },
        body: JSON.stringify({
          path,
          article_slug: articleSlug,
          referrer,
          device,
          browser,
        }),
      });
    } catch (bErr) {
      console.warn("[Analytics Track Forward] Oracle VM forward notice:", bErr);
    }

    return NextResponse.json({ success: true });
  } catch (err: any) {
    console.error("[API Analytics Track] Error:", err);
    return NextResponse.json({ success: false, error: err?.message }, { status: 500 });
  }
}
