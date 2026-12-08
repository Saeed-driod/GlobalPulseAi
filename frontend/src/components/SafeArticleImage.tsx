"use client";

import React from "react";
import Image from "next/image";
import { getPollinationsFallback, isAllowedNextImageHost } from "../lib/imageOptimizer";

interface SafeArticleImageProps {
  src: string;
  alt: string;
  title?: string;
  category?: string;
  articleId?: number;
  priority?: boolean;
  sizes?: string;
  className?: string;
}

export const SafeArticleImage: React.FC<SafeArticleImageProps> = ({
  src,
  alt,
  title = "",
  category = "AI & Tech",
  articleId,
  priority = false,
  sizes = "(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 400px",
  className = "object-cover",
}) => {
  const fallbackUrl = React.useMemo(() => {
    const seed = typeof articleId === "number" ? articleId : 100;
    return getPollinationsFallback(title || alt, category, seed);
  }, [articleId, title, alt, category]);

  const [imgSrc, setImgSrc] = React.useState<string>(src);

  React.useEffect(() => {
    setImgSrc(src);
  }, [src]);

  return (
    <Image
      src={imgSrc}
      alt={alt}
      fill
      priority={priority}
      sizes={sizes}
      unoptimized={!isAllowedNextImageHost(imgSrc)}
      className={className}
      onError={() => {
        if (imgSrc !== fallbackUrl) {
          setImgSrc(fallbackUrl);
        }
      }}
    />
  );
};
