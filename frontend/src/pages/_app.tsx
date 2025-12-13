import { AuthProvider } from "@better-auth/react";
import { UserProvider } from "../context/UserProvider";
import type { AppProps } from "next/app";
import "../styles/globals.css";


const betterAuthOptions = {
  // Your Better Auth project URL
  url: process.env.NEXT_PUBLIC_BETTER_AUTH_URL,
};

function MyApp({ Component, pageProps }: AppProps) {
  return (
    <AuthProvider options={betterAuthOptions}>
      <UserProvider>
        <Component {...pageProps} />
      </UserProvider>
    </AuthProvider>
  );
}

export default MyApp;
