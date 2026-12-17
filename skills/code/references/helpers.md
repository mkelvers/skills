# Helpers, constants and wrappers

Where small pieces of code go inside a file. For classes, state and module design, see [classes-and-state.md](classes-and-state.md).

## Helpers

A separate helper costs the reader a jump away and back. It has to pay for that.

- **Used once:** write it inside the function that uses it.
- **Used a few times and short:** usually inline too. Keep it separate when the logic must stay identical in every place.
- **Used widely, or real logic with a meaning of its own:** a named function, or a method on the class that owns the data.
- **Don't create a file, class or module just to hold one or two small functions.**

```ts
// ✗ A one-line helper with one caller, in a place of its own.
function slug(title: string): string {
  return title.trim().toLowerCase().replaceAll(/\s+/gu, "-");
}

export function articlePath(article: Article): string {
  return `/articles/${slug(article.title)}`;
}
```

```ts
// ✓ The step is named where it happens.
export function articlePath(article: Article): string {
  const slug = article.title.trim().toLowerCase().replaceAll(/\s+/gu, "-");

  return `/articles/${slug}`;
}
```

When a long algorithm reads better as named steps, name them even if each runs once. A name earns its place when it tells the reader *what* happens and spares them reading *how*. Don't extract three obvious lines.

## Constants

Write a constant used in one place where it is used, as a named local when the name explains a magic value.

Keep anything that must be created once at module level or as a static field: compiled regular expressions and schemas on hot paths, formatters, caches, registries, pools. Moving those into a function body rebuilds them on every call.

## No thin wrappers

Don't write a function whose whole body forwards its arguments to another call. It adds a name to learn and a hop to follow, and does nothing.

```ts
// ✗ Callers could call fetchOrder directly.
export function getOrder(id: string) {
  return fetchOrder(http, id);
}
```

A function earns its place when it holds real logic, owns a contract callers depend on (validation, retries, translating errors), or is a boundary the architecture defines, such as a repository, port or adapter. A designed layer is not a wrapper, even when one method happens to forward.
