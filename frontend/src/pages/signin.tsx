import { SignIn } from "@better-auth/react";
import { useRouter } from "next/router";

export default function SignInPage() {
  const router = useRouter();

  return (
    <div style={{ display: "flex", justifyContent: "center", alignItems: "center", height: "100vh" }}>
      <SignIn
        onSuccess={() => router.push("/")}
        // You can customize the appearance and behavior of the SignIn component here
      />
    </div>
  );
}
