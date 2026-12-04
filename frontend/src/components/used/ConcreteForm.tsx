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
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

const formSchema = z.object({
  cement: z.number().min(0),
  blast_furnace_slag: z.number().min(0),
  fly_ash: z.number().min(0),
  water: z.number().min(0),
  superplasticizer: z.number().min(0),
  coarse_aggregate: z.number().min(0),
  fine_aggregate: z.number().min(0),
  age: z.number().min(1),
  model: z.enum(["knn", "linear_regression", "gradient_boosting", "gpr"]),
});

type FormValues = z.infer<typeof formSchema>;

type IngredientName = Exclude<keyof FormValues, "model">;

type InputField = {
  name: IngredientName;
  label: string;
  step: "any" | "1";
};

type ModelName = FormValues["model"];

type ModelOption = {
  value: ModelName;
  label: string;
};

type PredictionResponse = {
  predicted_strength_mpa: number;
};

const inputFields: InputField[] = [
  { name: "cement", label: "Cement (kg/m³)", step: "any" },
  {
    name: "blast_furnace_slag",
    label: "Blast Furnace Slag (kg/m³)",
    step: "any",
  },
  { name: "fly_ash", label: "Fly Ash (kg/m³)", step: "any" },
  { name: "water", label: "Water (kg/m³)", step: "any" },
  {
    name: "superplasticizer",
    label: "Superplasticizer (kg/m³)",
    step: "any",
  },
  {
    name: "coarse_aggregate",
    label: "Coarse Aggregate (kg/m³)",
    step: "any",
  },
  {
    name: "fine_aggregate",
    label: "Fine Aggregate (kg/m³)",
    step: "any",
  },
  {
    name: "age",
    label: "Concrete Age (days)",
    step: "1",
  },
];

const modelOptions: ModelOption[] = [
  {
    value: "knn",
    label: "KNN Regression",
  },
  {
    value: "linear_regression",
    label: "Linear Regression",
  },
  {
    value: "gradient_boosting",
    label: "Gradient Boosting",
  },
  {
    value: "gpr",
    label: "Gaussian Process Regression",
  }
];

export function ConcreteForm() {
  const form = useForm<FormValues>({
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
      model: "knn",
    },
  });

  const [prediction, setPrediction] = React.useState<number | null>(
    null,
  );

  const [isSubmitting, setIsSubmitting] =
    React.useState<boolean>(false);

  async function onSubmit(data: FormValues): Promise<void> {
    setIsSubmitting(true);
    setPrediction(null);

    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/predict/concrete`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(data),
        },
      );

      if (!response.ok) {
        throw new Error(
          "The backend could not process the prediction.",
        );
      }

      const result: PredictionResponse = await response.json();

      setPrediction(result.predicted_strength_mpa);

      toast.success("Prediction completed successfully");
    } catch (error: unknown) {
      const message =
        error instanceof Error
          ? error.message
          : "An unexpected error occurred.";

      toast.error(message);
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <Card className="w-full">
      <CardHeader>
        <CardTitle>Concrete Mixture</CardTitle>

        <CardDescription>
          Enter ingredient quantities in kg/m³ and the concrete curing
          age in days.
        </CardDescription>
      </CardHeader>

      <CardContent>
        <form
          id="concrete-form"
          onSubmit={form.handleSubmit(onSubmit)}
        >
          <FieldGroup className="grid gap-6 sm:grid-cols-2">
            <Controller
              name="model"
              control={form.control}
              render={({ field, fieldState }) => (
                <Field data-invalid={fieldState.invalid}>
                  <FieldLabel htmlFor="concrete-model">
                    Prediction Model
                  </FieldLabel>

                  <Select
                    value={field.value}
                    onValueChange={field.onChange}
                  >
                    <SelectTrigger id="concrete-model">
                      <SelectValue placeholder="Select a model">
                        {
                          modelOptions.find(
                            (model) =>
                              model.value === field.value,
                          )?.label
                        }
                      </SelectValue>
                    </SelectTrigger>

                    <SelectContent>
                      {modelOptions.map((model) => (
                        <SelectItem
                          key={model.value}
                          value={model.value}
                        >
                          {model.label}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>

                  {fieldState.invalid && (
                    <FieldError errors={[fieldState.error]} />
                  )}
                </Field>
              )}
            />

            {inputFields.map((input) => (
              <Controller
                key={input.name}
                name={input.name}
                control={form.control}
                render={({ field, fieldState }) => (
                  <Field data-invalid={fieldState.invalid}>
                    <FieldLabel
                      htmlFor={`concrete-${input.name}`}
                    >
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
                          value === ""
                            ? undefined
                            : Number(value),
                        );
                      }}
                      aria-invalid={fieldState.invalid}
                    />

                    {fieldState.invalid && (
                      <FieldError
                        errors={[fieldState.error]}
                      />
                    )}
                  </Field>
                )}
              />
            ))}
          </FieldGroup>
        </form>

        {prediction !== null && (
          <div className="mt-6 rounded-lg border bg-muted p-6 text-center">
            <p className="text-sm text-muted-foreground">
              Estimated Compressive Strength
            </p>

            <p className="mt-2 text-4xl font-bold">
              {prediction.toFixed(2)} MPa
            </p>
          </div>
        )}
      </CardContent>

      <CardFooter className="flex justify-end gap-3">
        <Button
          type="button"
          variant="outline"
          onClick={() => form.reset()}
        >
          Reset
        </Button>

        <Button
          type="submit"
          form="concrete-form"
          disabled={isSubmitting}
        >
          {isSubmitting ? "Calculating..." : "Estimate Strength"}
        </Button>
      </CardFooter>
    </Card>
  );
}