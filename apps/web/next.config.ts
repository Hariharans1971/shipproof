import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  transpilePackages: ["@shipproof/ui", "@shipproof/contracts", "@shipproof/api-client"],
};

export default nextConfig;
