# Experience first

Use when product, UX, or feature-scope trade-offs come up. When convenience for the builder conflicts with the experience of the user, favor the user. See the [library contract](../contract.md).

## Guidance

- Justify every feature, control, and option.
- Offer less and polish it. A few polished features are better than many rough ones.
- Test design decisions cheaply before committing, such as in throwaway HTML, when the task authorizes building.
- Get the details right: transitions, alignment, spacing, feedback, and error states.
- Tighten the core loop. Every feature serves the central workflow or gets out of the way.

## Identify the user

The user is whoever consumes the work. For a UI, that is the end user. For a library or internal API, it is the colleague who imports it. The engineer who maintains the code next is also a user. Weigh each experience the same way and explain impact from that person's view.

Use [Foundational thinking](foundational-thinking.md) for the order of work and this principle for the target. Foundations should serve the experience.

Cutting or adding a requested feature changes scope. Present it as a choice for the user.

## Related

- skill://brainstorming
- skill://impeccable for frontend design work
