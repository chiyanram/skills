# Angular and TypeScript notes

Read this when the change touches TypeScript types or an Angular component, template or `tsconfig`. The general rules
are in [SKILL.md](SKILL.md).

## TypeScript types

- Keep `strict` and `strictTemplates` on and fix the type error, never set a strict flag to `false`, because a
  disabled check lets null and type errors through to runtime.
- Type a value of unknown shape as `unknown` and narrow it, never `any`, because `any` turns off checking on every use.
  An `any` a fix cannot remove takes a suppression scoped to one declaration, with a comment saying why.
- Add a check or fix the type; never silence the compiler with a non-null `!` or an `as` cast, because each hides a
  runtime crash the compiler could catch. Check a value against a type with `satisfies`, and narrow a union by its
  discriminant, `in`, `typeof` or an `isX` predicate.
- Model variants as a union with a `kind` literal, never one type with a bag of optional fields, because the bag lets
  a value hold fields from two variants at once.
- Give each id or unit its own branded type, such as `string & { readonly __brand: "LoanId" }`, made only by a guard
  that checks it, because two plain strings swap with no error.
- Make a type guard check every field its name claims, because a guard that lies hides the bug behind a safe name.
- Use a non-empty tuple `[T, ...T[]]` only where the plain array forces a `!`, a cast or a "cannot happen" throw.
- Build partial test data with a typed helper, such as `fromPartial` from `@total-typescript/shoehorn`, never `as`,
  because an `as` in a test hides the same shape errors it hides in code.
- End a `switch` over a union with `const _exhaustive: never = x` in the default arm, because without it a new variant
  compiles with no case.
- Derive frontend DTO types from the backend's OpenAPI schema, a type from the repo's schema library (`z.infer`), and
  a variant from `Pick`, `Omit` or `ReturnType`, never a hand-written parallel type, because a copy drifts when the
  schema changes.

## Angular components

- Write standalone components, never an NgModule, and omit `standalone: true`, which is the default, because NgModule
  declarations hide each component's dependencies.
- Keep every component on OnPush: set it on Angular 21, omit it on 22 and later. Never add `Eager`, `Default` or
  Zone.js, and remove the `Eager` the v22 migration adds, because an eager component re-checks its whole subtree on
  every event.
- Hold component state in `signal()` and derived state in `computed()`. Use `effect()` only for side effects, never to
  copy state, because a hand-synced copy stays stale when its source loads later.

**Bad**: `visibleLoans` is a copy one handler syncs. When the loans load after the member picks a branch, the list
stays empty. An `effect()` that calls `.set()` makes the same copy.
```ts
readonly loans = signal<Loan[]>([]);
readonly branch = signal('all');
readonly visibleLoans = signal<Loan[]>([]);

onBranchChange(branch: string): void {
  this.branch.set(branch);
  this.visibleLoans.set(this.loans().filter((loan) => branch === 'all' || loan.branch === branch));
}
```
**Good**: the list is derived from both signals, so it is right whichever changes first.
```ts
readonly loans = signal<Loan[]>([]);
readonly branch = signal('all');
readonly visibleLoans = computed(() =>
  this.loans().filter((loan) => this.branch() === 'all' || loan.branch === this.branch()),
);

onBranchChange(branch: string): void {
  this.branch.set(branch);
}
```

- Declare inputs, outputs and two-way bindings with `input()`, `output()` and `model()`, queries with `viewChild()`,
  and host bindings in `host: {}`, never the `@Input`, `@Output`, `@ViewChild`, `@HostBinding` or `@HostListener`
  decorators, because decorator inputs are not signals that `computed()` can read.
- Inject with `inject()` in a field initialiser, never through constructor parameters, because constructor injection
  does not work in functional guards and interceptors, and the code ends up with two styles.
- Bind a subscription that outlives one HTTP call with `takeUntilDestroyed()`, or render it with the `async` pipe,
  because an unbound subscription keeps a destroyed component alive. Call `takeUntilDestroyed()` without a
  `DestroyRef` only in a constructor or field initialiser.

## Angular templates

- Use `@if`, `@for` with `track`, `@switch`, `[class.x]` and `[style.x]`, never `*ngIf`, `*ngFor`, `ngClass`,
  `ngStyle` or `CommonModule`, because the directives add runtime cost and `@for` without a stable `track` rebuilds
  the DOM.
- Make anything clickable a `<button type="button">`, or an `<a>` when it navigates, never a clickable `div`, `span`
  or `tr`, because a `div` cannot take focus and a bare `<button>` submits its form.
- Give an icon-only button an `aria-label` or visually hidden text, not only a `title`, because assistive technology
  exposes `title` inconsistently and keyboard and touch users never see it.
