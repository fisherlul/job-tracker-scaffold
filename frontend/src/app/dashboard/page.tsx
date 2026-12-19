"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import { ApiError, api, type User } from "@/lib/api";

export default function DashboardPage() {
  const router = useRouter();
  const [user, setUser] = useState<User | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api
      .me()
      .then(setUser)
      .catch((err) => {
        if (err instanceof ApiError && err.status === 401) router.replace("/login");
        else setError("Could not reach the API. Is the backend running?");
      });
  }, [router]);

  async function logout() {
    await api.logout();
    router.replace("/login");
  }

  if (error) return <p className="p-6 text-red-700">{error}</p>;
  if (!user) return <p className="p-6 text-gray-500">Loading…</p>;

  return (
    <main className="mx-auto max-w-3xl p-6">
      <header className="flex items-center justify-between">
        <h1 className="text-2xl font-semibold text-gray-900">Hello, {user.full_name ?? user.email}</h1>
        <button onClick={logout} className="rounded-md border border-gray-300 px-3 py-1.5 text-sm hover:bg-gray-100">
          Sign out
        </button>
      </header>
      <p className="mt-4 text-gray-600">
        You are signed in as {user.email}. Your applications board will appear here in milestone 3.
      </p>
    </main>
  );
}
