import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  images: {
    remotePatterns: [
      "assets-prd.ignimgs.com",
      "assets.science.nasa.gov",
      "cdn.arstechnica.net",
      "cdn.sanity.io",
      "e0.365dm.com",
      "e1.365dm.com",
      "feeds.npr.org",
      "filecdn.minimax.chat",
      "i.guim.co.uk",
      "ichef.bbci.co.uk",
      "iili.io",
      "image.pollinations.ai",
      "images.ctfassets.net",
      "images.unsplash.com",
      "kottke.org",
      "media.npr.org",
      "npr.brightspotcdn.com",
      "p.imgci.com",
      "platform.theverge.com",
      "scx1.b-cdn.net",
      "static.politico.com",
      "techcrunch.com",
      "theglobalpulseai.com",
      "variety.com",
      "www.engadget.com",
      "www.nasa.gov",
      "www.sciencedaily.com",
    ].map((hostname) => ({ protocol: "https" as const, hostname })),
  },
  async redirects() {
    return [
      {
        source: "/:path*",
        has: [
          {
            type: "host",
            value: "globalpulseai.vercel.app",
          },
        ],
        destination: "https://theglobalpulseai.com/:path*",
        permanent: true,
      },
      {
        source: "/movies",
        destination: "/sports",
        permanent: true,
      },
      {
        source: "/news/openai-and-anthropic-identify-cryptography-weaknesses",
        destination: "/news/openai-and-anthropic-identify-encryption-weaknesses",
        statusCode: 301,
      },
    ];
  },
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          {
            key: "Referrer-Policy",
            value: "strict-origin-when-cross-origin",
          },
          {
            key: "X-Content-Type-Options",
            value: "nosniff",
          },
          {
            key: "X-Frame-Options",
            value: "SAMEORIGIN",
          },
          {
            key: "Permissions-Policy",
            value: "camera=(), geolocation=(), payment=()",
          },
        ],
      },
      {
        source: "/assets/:path*",
        headers: [
          {
            key: "Cache-Control",
            value: "public, max-age=86400, stale-while-revalidate=604800",
          },
        ],
      },
    ];
  },
};

export default nextConfig;
