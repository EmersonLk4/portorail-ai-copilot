"use client";

import { useEffect, useState } from "react";

const apiUrl = process.env.NEXT_PUBLIC_API_URL;

export default function Home() {
  const [status, setStatus] = useState(
    apiUrl ? "A verificar a API..." : "URL da API não configurada.",
  );

  useEffect(() => {
    if (!apiUrl) {
      return;
    }

    const controller = new AbortController();

    fetch(`${apiUrl}/health`, { signal: controller.signal })
      .then((response) => {
        if (!response.ok) {
          throw new Error("A API respondeu com erro.");
        }

        return response.json();
      })
      .then((data) => setStatus(`Estado da API: ${data.status}`))
      .catch((error: unknown) => {
        if (error instanceof DOMException && error.name === "AbortError") {
          return;
        }
        setStatus("Não foi possível contactar a API.");
      });

    return () => controller.abort();
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 p-8 text-white">
      <section className="mx-auto max-w-4xl space-y-6">
        <p className="text-sm text-cyan-400">
          PORTORAIL AI COPILOT
        </p>

        <h1 className="text-4xl font-bold">
          Visibilidade entre a ferrovia e o porto
        </h1>

        <p className="text-slate-300">
          Plataforma para acompanhar a carga do comboio ao porto no Corredor
          de Nacala: atrasos, permanência e previsibilidade, com dados
          operacionais reais.
        </p>

        <div className="rounded-xl border border-slate-700 p-4">
          <h2 className="mb-2 text-lg font-semibold">
            Ligação ao backend
          </h2>

          <p aria-live="polite">{status}</p>
        </div>
      </section>
    </main>
  );
}