import nextConfig from "eslint-config-next/core-web-vitals";
import tseslint from "typescript-eslint";

export default [
  ...nextConfig,
  ...tseslint.configs.recommended,
  {
    ignores: [".next/**", "node_modules/**", "next-env.d.ts"],
  },
];
