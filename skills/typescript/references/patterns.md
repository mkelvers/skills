# TypeScript patterns

Code examples for each rule in `SKILL.md`. The principles are language-agnostic. See Type system discipline in `SKILL.md` and Boundary discipline in the **architecture** skill.

## Branded types

Brand primitives so they can't be mixed up. Validate once at the boundary. Downstream code trusts the type.

```ts
type AgentId = string & { readonly __brand: "AgentId" };

function isAgentId(input: string): input is AgentId {
  return isUUID(input);
}

function parseAgentId(input: string): AgentId {
  if (!isAgentId(input)) {
    throw new Error(`Invalid agent id: ${input}`);
  }

  return input;
}

function focusAgent(id: AgentId): void {
  // input is trusted
}
```

Match the `readonly __brand: "X"` shape. Don't invent a new convention.

## Discriminated unions

Model variants with a literal discriminant. Every variant shares the field name and each variant's value is unique, so impossible combinations can't be represented.

```ts
// ✗ Boolean plus optionals lets contradictory states exist.
type DiffState = {
  loading: boolean;
  diff?: GitDiff;
  error?: string;
};

// ✓ Only valid states exist.
type DiffState =
  | {
      kind: "loading";
    }
  | {
      kind: "ready";
      diff: GitDiff;
    }
  | {
      kind: "error";
      error: string;
    };
```

Pick one discriminant name (`kind`, `type`, `tag`) and stick to it.

## Constructive modeling

Build the type from parts that are all legal instead of restricting a loose type with runtime checks.

Non-empty, through a variadic tuple:

```ts
type NonEmpty<T> = [T, ...T[]];

// ✗ T[] plus a length check every caller must repeat.
function pickWinner(entries: string[]): string {
  if (entries.length === 0) {
    throw new Error("no entries");
  }

  return entries[Math.floor(Math.random() * entries.length)];
}

// ✓ An empty value of the type can't exist.
function pickWinner(entries: NonEmpty<string>): string {
  return entries[Math.floor(Math.random() * entries.length)];
}
```

Where a plain `T[]` arrives, narrow once with a guard. The fact then travels in the type:

```ts
const isNonEmpty = <T>(values: T[]): values is NonEmpty<T> => values.length > 0;
```

Even length, as pairs:

```ts
type Pairs<T> = [T, T][];
```

A time range, as start plus duration:

```ts
// ✗ A comment holds the invariant.
type TimeRange = {
  start: Date;
  end: Date; // start <= end
};

// ✓ A negative range can't be written. Derive the end when needed.
type TimeRange = {
  start: Date;
  durationMs: number;
};
```

Keep `durationMs` a plain number. Brand it only if a raw number could be passed where a duration is expected, not by reflex. Pick the representation that makes the bad state unconstructable, then expose the reading you need on top (`pairs.flat()`, a `rangeEnd()` helper).

## Simplest total type

Don't strengthen everything. Keep `T[]` when every operation on it is total:

```ts
const sum = (values: number[]) => values.reduce((total, value) => total + value, 0); // [] is 0, fine
```

Strengthen when the loose type forces a lie at a use site. The tells are `!`, `values[0] as T`, and a "should never happen" throw:

```ts
// ✗ Partiality smuggled past the compiler.
function newestSession(sessions: Session[]): Session {
  return sessions.at(0)!;
}

// ✓ Strengthen the input and the assertion disappears.
function newestSession(sessions: NonEmpty<Session>): Session {
  return sessions[0];
}
```

Weakening the result to `Session | undefined` is the other total signature.

## `unknown` over `any`

External data is always `unknown`. Narrow before use.

```ts
// ✗ `any` turns off every check on the input.
function handle(input: any) {
  return input.foo.bar;
}

// ✓ `unknown` forces a check before any access.
function handle(input: unknown) {
  if (typeof input === "object" && input !== null && "foo" in input) {
    // narrowed, and the compiler checks every access
  }
}
```

External sources include RPC payloads, `JSON.parse`, `postMessage`, IPC, file contents, environment variables and database results.

## Schemas before hand-rolled guards

Before writing a property-by-property type guard for external data, look for the repository's runtime schema library and existing schemas. Let one schema own validation and derive the TypeScript type from it. Don't maintain a schema, a duplicate interface and a guard that can drift apart.

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});

type User = z.infer<typeof UserSchema>;

function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

Use `safeParse` when failure is an expected branch. Use the equivalent inference helper when the repository uses another schema library. Don't add a schema dependency for one guard. Put defaults in the schema (`z.number().default(20)`), set once rather than at every read.

## No `as` casts

Every `as` is a potential runtime crash. Cast only after the type system has verified the claim.

```ts
// ✗ The cast claims a shape nothing checked.
const user = data as User;

// ✗ The guard checks one field and claims the whole shape.
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// ✓ The schema checks the data, and the type follows it.
const UserSchema = z.object({
  id: z.string(),
  name: z.string(),
});

type User = z.infer<typeof UserSchema>;

function parseUser(data: unknown): User {
  return UserSchema.parse(data);
}
```

When the type comes first, annotate the validator with the type it proves. The compiler then rejects a validator that proves less than the type. Remove `name` from the object below and the assignment fails to compile.

```ts
type User = {
  id: string;
  name: string;
};

const UserSchema: z.ZodType<User> = z.object({
  id: z.string(),
  name: z.string(),
});
```

When refactoring an `as` out of existing code, find why TypeScript can't infer:

- Missing discriminant: add one and switch to a discriminated union.
- Source type too wide (such as `Record<string, unknown>`): narrow it.
- Untyped boundary: parse with the schema that owns the shape. Add a schema only where none exists.
- Truly inexpressible: use a branded type or `satisfies`.

## Narrowing hierarchy

From best to last resort:

1. **Discriminated union `switch` or `if`.** The compiler narrows automatically.
2. **`in` operator.** `"key" in value` narrows to the variants that have that key.
3. **`typeof` and `instanceof`.** For primitives and class instances.
4. **User-defined type guard.** When the above aren't enough.
5. **`as` cast.** Only after validation.

```ts
function area(shape: Shape): number {
  if ("radius" in shape) {
    return Math.PI * shape.radius ** 2;
  }

  return shape.width * shape.height;
}
```

## Type guards

A guard must verify the claim. A lying guard is worse than `as`, because the bug hides behind a name that says it's safe.

```ts
function isCircle(shape: Shape): shape is Shape & { kind: "circle" } {
  return shape.kind === "circle";
}
```

Prefer discriminant narrowing when possible.

## Exhaustiveness

In default arms, assign the value to a `never`-typed local.

```ts
// A switch that returns a value.
function area(shape: Shape): number {
  switch (shape.kind) {
    case "circle":
      return Math.PI * shape.radius ** 2;
    case "rect":
      return shape.width * shape.height;
    default: {
      const _exhaustive: never = shape;
      return _exhaustive;
    }
  }
}

// A switch that only runs statements.
function draw(shape: Shape): void {
  switch (shape.kind) {
    case "circle":
      drawCircle(shape);
      break;
    case "rect":
      drawRect(shape);
      break;
    default: {
      const _exhaustive: never = shape;
      void _exhaustive;
    }
  }
}
```

## `satisfies` over `as`

`satisfies` validates without widening literal types.

```ts
// ✗ Widens and loses the literal types.
const config = {
  theme: "dark",
  columns: 3,
} as Config;

// ✓ Validates and keeps the literal types.
const config = {
  theme: "dark",
  columns: 3,
} satisfies Config;
// config.theme is "dark", not string
```

## Boundary validation

Validate once where data crosses in. Trust types inside.

- **Wire formats** (proto, JSON-RPC): parse so unknown fields are ignored, so forward-compatible changes don't break old clients.
- **Persisted JSON:** a versioned blob, with the parse wrapped so a bad file is reported, not crashed on.
- **Don't re-validate** deep in call chains.

## Schema-derived types

When a `.proto`, OpenAPI spec, GraphQL schema or database migration already defines a shape, derive from the generated types instead of duplicating them.

```ts
// ✗ A duplicate shape that drifts when the schema changes.
type CheckSummary = {
  totalCount: number;
  checks: {
    name: string;
    status: string;
  }[];
};

// ✓ Derive from the generated type.
import type { ChecksMessage } from "./generated/checks";

function renderChecks(summary: Pick<ChecksMessage, "totalCount" | "checks">) {
  // ...
}
```

Reach for `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited` and `typeof` before writing a new interface.

## Object args

```ts
// ✗ Swap two arguments and it still compiles.
openFile(uri, startLine, endLine);

// ✓ Order-independent and self-documenting.
openFile({
  uri,
  selection: {
    startLine: 10,
    endLine: 12,
  },
});
```

Skip this on hot paths: per-frame render, tokenizers, parsers, anything in a tight loop where the allocation matters.

## Error classes

Throw classes callers can catch by type. Set `name`. Keep the cause when translating a lower-level error. A caught value is `unknown`, so narrow it with `instanceof` before reading it.

```ts
// ✗ Callers parse the message to know what happened.
throw new Error("NOT_FOUND");

// ✓ A class callers can catch by type.
export class OrderNotFoundError extends Error {
  constructor(readonly id: string, options?: ErrorOptions) {
    super(`Order ${id} does not exist`, options);
    this.name = "OrderNotFoundError";
  }
}

throw new OrderNotFoundError(order.id, { cause: error });
```

Return a discriminated union for expected outcomes the caller must branch on, such as validation results. Don't do it for failures the caller can't act on.

## Generics

A type parameter carries a real relationship: what goes in decides what comes out.

```ts
// ✓ The item type flows from input to output.
function chunk<T>(values: readonly T[], size: number): T[][] {
  // ...
}

// ✗ The parameter adds nothing a plain type wouldn't.
function wrap<T>(value: T) {
  return {
    value,
  };
}
```

Start concrete. Add a type parameter when a second real use needs it.

## Absence

Use `null` or `undefined` only when absence is a real state, and model it explicitly. Don't make a field optional to avoid deciding when it exists. If a value must exist once an object is created, make the constructor or schema require it.

## TSDoc

Document exported functions, classes and types when they have requirements the types don't show: input assumptions, side effects, lifecycle, and failures callers handle differently. Describe behaviour, not the algorithm.

```ts
// ✗ Restates the name.
/** Gets the order. */
export async function order(id: string): Promise<Order> {}

// ✓ Says which identifier, and what happens when it's missing.
/**
 * Loads an order by its public order number.
 *
 * @throws {@link OrderNotFoundError} When no order has that number.
 */
export async function order(number: string): Promise<Order> {}
```

## Review checklist

- Casts from parsed or external data, and interfaces that duplicate a schema.
- An interface with one implementation, a factory where `new` would do, a generic with one use.
- `as unknown as`, unexplained `!`, `any` standing in for validation.
- Optional fields modelling what should be a union of states.
- Thrown strings, lost `cause`, caught errors read without narrowing.
