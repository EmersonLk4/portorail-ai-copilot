import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Servidor autónomo e leve para a imagem Docker (inclui só as dependências necessárias).
  output: "standalone",
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
