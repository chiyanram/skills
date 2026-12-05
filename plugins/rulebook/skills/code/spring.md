# Spring notes

Read this when the change touches a Spring bean, a setting, startup, a proxy or a transaction. The general rules are in
[SKILL.md](SKILL.md).

## Spring beans

- Give each bean one constructor that takes every required dependency into a `final` field, without `@Autowired`, and
  no second constructor for tests. Never inject through a field or setter, because the bean can then start with a null
  dependency. Tests may use `@Autowired`.
- Take an optional collaborator as `ObjectProvider<T>` and resolve it where it is used, never in the constructor or a
  `@Bean` method, so its absence is a decision in code, not a null.
- Cut every bean dependency cycle. Where it cannot be cut, inject `ObjectProvider<T>` and resolve it at call time,
  because a constructor cycle fails startup and an AOT context refuses it.
- Never inject a prototype-, request- or session-scoped bean straight into a singleton. Inject `ObjectProvider<T>` and
  resolve it per use, because the singleton keeps the first instance forever.
- Never enable global lazy initialization, because a misconfigured bean then fails on first use, not at startup.
- When only one implementation of an interface should run, give each one `@ConditionalOnProperty` for its own value so
  exactly one matches and an unset value fails startup. Never select it with `@Primary`, `@Fallback` or a
  `@ConditionalOnMissingBean` stub, because each builds or hides the choice in code, not configuration. `@Primary` or
  `@Qualifier` is right only when both must exist at once and callers pick one.
- Prove each property-selected bean with an `ApplicationContextRunner` spec: one case per value, one for the missing
  value, because a wrong bean choice otherwise ships with no failing test.
- Put `@ConditionalOnBean` and `@ConditionalOnMissingBean` only on auto-configuration classes, because the conditions
  see only the definitions processed so far, and only auto-configuration loads after every user bean.
- Declare each configuration class `@Configuration(proxyBeanMethods = false)` and pass collaborators as `@Bean` method
  parameters, never by calling another `@Bean` method, because without the proxy a direct call builds a second
  instance.
- Declare a `@Bean` method's return type as the most specific type it builds, because before creation the container
  and type-based conditions see only the declared type. Callers still inject the interface.
- Put `@EnableScheduling`, `@EnableAsync` and `@Enable*Auditing` on a dedicated `@Configuration`, never on the
  `@SpringBootApplication` class, because every slice test loads the main class and so turns them on.

## Spring settings

- Bind related settings to one `@Validated` `@ConfigurationProperties` record with Jakarta constraints, each key read
  in one place. Use `@Value` only for a lone scalar no other class reads, because scattered `@Value` reads each carry
  their own default and skip validation.
- Register a settings record with `@EnableConfigurationProperties` or `@ConfigurationPropertiesScan`, never as
  `@Component` or a `@Bean` method, because constructor binding does not apply to a record made that way.
- Prove with an `ApplicationContextRunner` that a missing and an invalid value fail startup, because otherwise a bad
  value shows only when the code first reads it.
- Read configuration only through binding or the `Environment`, as kebab-case keys under the app's own prefix. Never
  call `System.getenv` or put an env-var name in `@Value` or `@ConditionalOnProperty`, because that skips config-tree
  secrets and tests cannot override it. State both `havingValue` and `matchIfMissing` on `@ConditionalOnProperty`.
- Bind times and sizes as `Duration` or `DataSize` with the unit in the value (`2s`), never a `long` key named `*-ms`
  or `*-seconds`, because a bare number hides its unit and seconds bind silently as milliseconds.
- Give a secret or a required endpoint no default, so its absence fails startup, because a shipped default credential
  or blank key runs production insecure.
- Never hold a secret as a plain `String` record component. Wrap it in a type whose `toString` redacts it, because a
  record's `toString` prints every component into logs.
- Use no `@Profile` and no `application-<profile>.yml` for environments. Vary settings by environment variables or a
  config tree and features by `@ConditionalOnProperty`, because profile configuration leaks test doubles. Test
  settings live in `src/test/resources/application.yml`.

## Spring startup

- Limit `@PostConstruct` to checking injected state. Move I/O, calls to other beans, and thread or container starts to
  an `ApplicationRunner` or `SmartLifecycle`, because `@PostConstruct` runs inside the singleton creation lock and can
  deadlock.
- Run startup work that must finish before traffic in an `ApplicationRunner`. Hand later work to another thread from
  `@EventListener(ApplicationReadyEvent.class)` and return at once, because event listeners must not run long tasks.
- Make a component that starts and stops background work (a listener container, a consumer loop) a `SmartLifecycle`
  bean, never `new`-ed and started by hand, because a hand-started one misses the context's shutdown phases.

## Spring proxies and transactions

- Call a method with a proxied annotation (`@Transactional`, `@Async`, `@Retryable`, `@Cacheable`) only from another
  bean. Move it to a second bean, with no self-injection and no `AopContext`, because a `this` call skips the proxy and
  the annotation does nothing.

**Bad**: the call goes through `this`, so no transaction starts and a failed insert leaves the stock reduced.
```java
@Service
class LoanService {
    void lend(final long bookId) {
        this.reserveCopy(bookId);
    }

    @Transactional
    void reserveCopy(final long bookId) {
        jdbc.sql("UPDATE copies SET on_shelf = on_shelf - 1 WHERE book_id = ?").param(bookId).update();
        jdbc.sql("INSERT INTO reservations (book_id) VALUES (?)").param(bookId).update();
    }
}
```
**Good**: the transactional method lives on a second bean, so the call crosses the proxy.
```java
@Service
class LoanService {
    private final CopyReservations reservations;

    LoanService(final CopyReservations reservations) {
        this.reservations = reservations;
    }

    void lend(final long bookId) {
        reservations.reserve(bookId);
    }
}
// CopyReservations: a second @Service; its @Transactional reserve(bookId) holds both writes
```

- Put `@Retryable` on the `@Transactional` method or on a caller with no open transaction, never inside an outer
  transaction, because each attempt then joins a transaction already marked rollback-only.
- Put `@Transactional(readOnly = true)` on a service class whose methods mostly read, and plain `@Transactional` on
  each write method, because without the read-only default every query pays for dirty checking.
