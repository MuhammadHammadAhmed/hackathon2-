import { SignUp } from "@better-auth/react";
import { useRouter } from "next/router";

export default function SignUpPage() {
  const router = useRouter();

  return (
    <div style={{ display: "flex", justifyContent: "center", alignItems: "center", height: "100vh" }}>
      <SignUp
        onSuccess={() => router.push("/")}
        // You can customize the appearance and behavior of the SignUp component here
      />
    </div>
  );
}
