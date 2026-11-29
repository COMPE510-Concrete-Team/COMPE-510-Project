"use client";

import * as React from "react";
import { zodResolver } from "@hookform/resolvers/zod";
import { Controller, useForm } from "react-hook-form";
import { toast } from "sonner";
import * as z from "zod";

import { Button } from "@/components/ui/button";
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from "@/components/ui/card";
import {
  Field,
  FieldError,
  FieldGroup,
  FieldLabel,
} from "@/components/ui/field";
import { Input } from "@/components/ui/input";

const formSchema = z.object({
  cement: z.number().min(0),
  blast_furnace_slag: z.number().min(0),
  fly_ash: z.number().min(0),
  water: z.number().min(0),
  superplasticizer: z.number().min(0),
  coarse_aggregate: z.number().min(0),
  fine_aggregate: z.number().min(0),
  age: z.number().min(1),
});

const inputFields = [
  { name: "cement", label: "Cement", step: "any" },
  {
    name: "blast_furnace_slag",
    label: "Blast Furnace Slag",
    step: "any",
  },
  { name: "fly_ash", label: "Fly Ash", step: "any" },
  { name: "water", label: "Water", step: "any" },
  {
    name: "superplasticizer",
    label: "Superplasticizer",
    step: "any",
  },
  {
    name: "coarse_aggregate",
    label: "Coarse Aggregate",
    step: "any",
  },
  {
    name: "fine_aggregate",
    label: "Fine Aggregate",
    step: "any",
  },
  { name: "age", label: "Concrete Age in Days", step: "1" },
];

export function ConcreteForm() {
  const form = useForm({
    resolver: zodResolver(formSchema),
    defaultValues: {
      cement: undefined,
      blast_furnace_slag: undefined,
      fly_ash: undefined,
      water: undefined,
      superplasticizer: undefined,
      coarse_aggregate: undefined,
      fine_aggregate: undefined,
      age: undefined,
    },
  });

  function onSubmit(data) {
    toast.success("Concrete ingredients submitted", {
      description: (
        <pre className="mt-2 max-w-[320px] overflow-x-auto rounded-md bg-slate-900 p-4 text-sm text-white">
          <code>{JSON.stringify(data, null, 2)}</code>
        </pre>
      ),
    });
  }

  return (
    <Card className="w-full">
      <CardHeader>
        <CardTitle>Concrete Mixture</CardTitle>
        <CardDescription>
          Enter the concrete ingredients and curing age.
        </CardDescription>
      </CardHeader>

      <CardContent>
        <form
          id="concrete-form"
          onSubmit={form.handleSubmit(onSubmit)}
        >
          <FieldGroup className="grid gap-6 sm:grid-cols-2">
            {inputFields.map((input) => (
              <Controller
                key={input.name}
                name={input.name}
                control={form.control}
                render={({ field, fieldState }) => (
                  <Field data-invalid={fieldState.invalid}>
                    <FieldLabel htmlFor={`concrete-${input.name}`}>
                      {input.label}
                    </FieldLabel>

                    <Input
                      id={`concrete-${input.name}`}
                      type="number"
                      min={input.name === "age" ? "1" : "0"}
                      step={input.step}
                      value={field.value ?? ""}
                      onChange={(event) => {
                        const value = event.target.value;

                        field.onChange(
                          value === "" ? undefined : Number(value),
                        );
                      }}
                      aria-invalid={fieldState.invalid}
                    />

                    {fieldState.invalid && (
                      <FieldError errors={[fieldState.error]} />
                    )}
                  </Field>
                )}
              />
            ))}
          </FieldGroup>
        </form>
      </CardContent>

      <CardFooter className="flex justify-end gap-3">
        <Button
          type="button"
          variant="outline"
          onClick={() => form.reset()}
        >
          Reset
        </Button>

        <Button type="submit" form="concrete-form">
          Estimate Strength
        </Button>
      </CardFooter>
    </Card>
  );
}