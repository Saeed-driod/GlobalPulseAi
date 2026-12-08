"use client";

import React, { useState, useEffect } from "react";
import Link from "next/link";
import { Article } from "../types/article";
import { ChevronRight } from "./Icons";

interface BreakingTickerProps {
  articles: Article[];
}

interface TickerAsset {
  symbol: string;
  price: string;
  change: string;
  isPositive: boolean;
}

export const BreakingTicker: React.FC<BreakingTickerProps> = ({ articles }) => {
  const [currentIndex, setCurrentIndex] = useState(0);
  const displayArticles = articles.length > 0 ? articles : [];

  const [assets, setAssets] = useState<TickerAsset[]>([
    { symbol: "BTC", price: "$76,440", change: "-0.4%", isPositive: false },
    { symbol: "ETH", price: "$2,250", change: "-0.1%", isPositive: false },
    { symbol: "SOL", price: "$91.20", change: "-0.7%", isPositive: false },
    { symbol: "XAU", price: "$2,748", change: "+0.4%", isPositive: true },
  ]);

  const [fearGreed, setFearGreed] = useState<{ value: number; sentiment: string }>({
    value: 34,
    sentiment: "Fear",
  });

  // Cycle breaking articles every 5 seconds
  useEffect(() => {
    if (displayArticles.length <= 1) return;
    const interval = setInterval(() => {
      setCurrentIndex((prev) => (prev + 1) % displayArticles.length);
    }, 5000);
    return () => clearInterval(interval);
  }, [displayArticles.length]);

  // Fetch live market data (Binance + Alternative.me Fear & Greed)
  useEffect(() => {
    let isMounted = true;
    const fetchTelemetry = async () => {
      try {
        const fngRes = await fetch("https://api.alternative.me/fng/?limit=1").catch(() => null);
        if (fngRes && fngRes.ok) {
          const fngData = await fngRes.json();
          if (fngData?.data?.[0] && isMounted) {
            setFearGreed({
              value: parseInt(fngData.data[0].value, 10) || 34,
              sentiment: fngData.data[0].value_classification || "Fear",
            });
          }
        }

        const cryptoRes = await fetch(
          'https://api.binance.com/api/v3/ticker/24hr?symbols=["BTCUSDT","ETHUSDT","SOLUSDT"]'
        ).catch(() => null);

        if (cryptoRes && cryptoRes.ok && isMounted) {
          const list: any[] = await cryptoRes.json();
          if (Array.isArray(list) && list.length > 0) {
            const mapped: Record<string, { price: string; change: string; isPositive: boolean }> = {};
            for (const item of list) {
              const p = parseFloat(item.lastPrice);
              const c = parseFloat(item.priceChangePercent);
              mapped[item.symbol] = {
                price: p >= 1000 ? `$${Math.round(p).toLocaleString()}` : `$${p.toFixed(2)}`,
                change: `${c >= 0 ? "+" : ""}${c.toFixed(1)}%`,
                isPositive: c >= 0,
              };
            }

            setAssets((prev) =>
              prev.map((a) => {
                const key = `${a.symbol}USDT`;
                if (mapped[key]) {
                  return {
                    ...a,
                    price: mapped[key].price,
                    change: mapped[key].change,
                    isPositive: mapped[key].isPositive,
                  };
                }
                return a;
              })
            );
          }
        }
      } catch {
        // quiet fallback
      }
    };

    fetchTelemetry();
    const interval = setInterval(fetchTelemetry, 60000);
    return () => {
      isMounted = false;
      clearInterval(interval);
    };
  }, []);

  if (displayArticles.length === 0) return null;
  const current = displayArticles[currentIndex];

  return (
    <div className="max-w-7xl mx-auto w-full px-2 sm:px-6 mt-1 sm:mt-1.5">
      <div className="neu-flat h-9 sm:h-10 px-2.5 sm:px-4 flex items-center justify-between gap-2 sm:gap-3 text-xs overflow-hidden">
        {/* Left: Breaking Wire Live Badge & Current Story */}
        <div className="flex items-center gap-2 sm:gap-2.5 overflow-hidden flex-1 min-w-0">
          <div className="bg-red-950/70 border border-red-500/40 text-red-400 px-2 sm:px-2.5 py-0.5 flex items-center gap-1.5 font-black tracking-widest text-[9px] sm:text-[10px] uppercase rounded-md shrink-0 shadow-[0_0_10px_rgba(239,68,68,0.3)]">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-red-500"></span>
            </span>
            <span>WIRE</span>
          </div>

          <Link
            href={`/news/${current.slug}`}
            className="truncate text-slate-200 hover:text-cyan-300 font-medium transition-colors flex items-center gap-1 group flex-1 min-w-0"
          >
            <span className="font-semibold text-xs group-hover:underline underline-offset-2 truncate">
              {current.title}
            </span>
            <ChevronRight className="w-3 h-3 text-slate-400 group-hover:text-cyan-300 shrink-0" />
          </Link>
        </div>

        {/* Right: Compact Live Financial Metrics (Fear/Greed + Live Assets) */}
        <div className="hidden md:flex items-center justify-end gap-2 shrink-0 pl-3 border-l border-white/10 font-mono text-[10px] min-w-[440px]">
          {/* Sentiment Badge */}
          <div className="neu-sm px-2 py-0.5 flex items-center gap-1.5 text-[10px] border border-white/5">
            <span
              className={`w-1.5 h-1.5 rounded-full ${
                fearGreed.value >= 60
                  ? "bg-emerald-400 shadow-[0_0_6px_rgba(52,211,153,0.7)]"
                  : fearGreed.value >= 40
                  ? "bg-amber-400 shadow-[0_0_6px_rgba(251,191,36,0.7)]"
                  : "bg-rose-500 shadow-[0_0_6px_rgba(244,63,94,0.7)]"
              }`}
            />
            <span className="text-slate-300 font-bold">
              {fearGreed.sentiment} <span className="text-slate-400">({fearGreed.value})</span>
            </span>
          </div>

          {/* Crypto & Gold rates */}
          {assets.map((item) => (
            <div key={item.symbol} className="neu-sm px-2 py-0.5 flex items-center gap-1.5 text-[10px] border border-white/5 tabular-nums">
              <span className={`font-bold ${item.symbol === "XAU" ? "text-amber-300" : "text-cyan-400"}`}>
                {item.symbol}
              </span>
              <span className="font-semibold text-white">{item.price}</span>
              <span className={`font-bold ${item.isPositive ? "text-emerald-400" : "text-rose-400"}`}>
                {item.change}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
