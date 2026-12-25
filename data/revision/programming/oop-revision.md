# Object-Oriented Programming Revision

## Core Pillars
**Encapsulation:** Bundle state and methods while protecting invariants through private fields and controlled access.
**Abstraction:** Expose essential operations and hide implementation.
**Inheritance:** Model an is-a relationship and reuse behavior.
**Polymorphism:** Use one interface to represent related implementations.

```text
Inheritance:       Account -> SavingsAccount
Composition:       Car -> Engine
Aggregation:       Team -> Players
```

## Relationships
Prefer composition over unnecessary inheritance. Composition models has-a ownership and is easier to change. Inheritance creates tight coupling and should represent a genuine subtype.

## SOLID
| Principle | Meaning |
|---|---|
| Single Responsibility | One reason to change |
| Open/Closed | Extend behavior without modifying stable code |
| Liskov Substitution | Subtypes preserve base behavior |
| Interface Segregation | Small, client-specific interfaces |
| Dependency Inversion | Depend on abstractions, not concretes |

## Polymorphism
Method overloading selects a method from parameter signatures at compile time. Method overriding substitutes a subtype implementation through dynamic dispatch at runtime.

**Common traps:** Overriding is not identical to overloading. A private or static method cannot be overridden normally. A reference type determines available interface, while a runtime type determines selected overridden behavior.

## Design Patterns
- Singleton: one scoped instance.
- Factory: centralize object creation.
- Builder: construct complex immutable objects step by step.
- Observer: one-to-many change notification.
- Strategy: interchangeable algorithm implementations.
- Decorator: add behavior through composition.
- Adapter: translate an incompatible interface.

## Quality
High cohesion means members support one responsibility. Low coupling reduces unintended impact. UML class diagrams show structure, attributes, methods and relationships; sequence diagrams show runtime interaction.
