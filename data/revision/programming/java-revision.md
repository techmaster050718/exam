# Java Revision

## Java Fundamentals
**Definition:** Java is a platform-independent, object-oriented language compiled to bytecode and executed by the JVM.
**Beginner explanation:** Source code is compiled to `.class` bytecode. The JVM loads, verifies and executes it.
**Working mechanism:** `javac` compiles source; class loaders load classes; the bytecode interpreter/JIT executes and optimizes code.
**Example:** `class Main { public static void main(String[] args) { System.out.println("Hello"); } }`
**Important terms:** JVM, JDK, JRE, bytecode, class loader, JIT, garbage collector.
**Common traps:** Java is portable through bytecode, not usually compiled directly to native machine code. `==` compares primitive values or object identity; `equals()` may compare logical value.

## Object Model
Every class is a type, and every non-primitive value is an object reference. Constructors initialize instances. `this` refers to the current object and `super` refers to superclass behavior.

| Feature | Class | Interface |
|---|---|---|
| State | Instance fields allowed | Public static final fields by convention |
| Constructors | Yes | No |
| Multiple inheritance | Not for implementation classes | Multiple interfaces supported |
| Default behavior | Concrete/abstract methods | Abstract, default and static methods |

## Collections
Use `ArrayList` for ordered indexed access, `LinkedList` when frequent insertion/removal around list nodes is relevant, `HashMap` for average O(1) key lookup, `TreeMap` for sorted keys, and `HashSet` for unique values without order guarantees.

**JVM memory:** Objects and arrays are stored in heap memory. Method frames and local variables are kept in thread stacks. Java 8 replaced PermGen with dynamically resizing Metaspace.

## Exceptions
Checked exceptions must be declared or handled. Runtime exceptions need not be checked. `try/catch/finally` handles and cleans up resources. Try-with-resources closes `AutoCloseable` resources automatically.

## Streams and Concurrency
Streams process collections through lazy intermediate operations such as `map` and `filter`, and terminal operations such as `collect`, `reduce` and `forEach`.
Use `ExecutorService` to manage threads, `Callable` for tasks returning values, `Future` for asynchronous results and synchronization primitives for shared mutable state.

## Short Revision
- Java source → bytecode → JVM.
- `overloading`: compile-time; `overriding`: runtime dispatch.
- `final`: class cannot extend, method cannot override, variable cannot reassign.
- Collections and Maps choose by ordering and lookup requirements.
- Garbage collection manages unreachable heap objects; `finalize` is not reliable cleanup.
