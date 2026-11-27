# OOP and SOLID

## OOP concepts

- **Inheritance** reuses and extends behavior from a parent class.
- **Overriding** lets a subclass specialize an inherited method.
- **Abstraction** defines required behavior without specifying each implementation.
- **Encapsulation** groups state and behavior; Python uses conventions such as `_internal` rather than enforced private fields.
- **Polymorphism** lets different implementations respond to the same method call.

Run `python OOPS_SOLID/oop_examples.py` from `phase4`.

## SOLID

- **SRP:** one responsibility and one primary reason to change.
- **OCP:** extend behavior without repeatedly changing stable client code.
- **LSP:** implementations honor the behavior promised by their base abstraction.
- **ISP:** clients depend on small, relevant interfaces.
- **DIP:** high-level policy depends on abstractions; inject implementation details.

Run `python OOPS_SOLID/solid_examples.py` from `phase4`. The order example is intentionally compact; real payment, inventory, and persistence integrations need transaction and failure handling.
