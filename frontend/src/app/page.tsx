import { ConcreteForm } from "@/components/used/ConcreteForm";

export default function Home() {
  return (
    <main className="mx-auto max-w-3xl p-8">
      <h1 className="mb-8 text-3xl font-bold">
        Concrete Strength Prediction
      </h1>

      <ConcreteForm />
    </main>
  );
}