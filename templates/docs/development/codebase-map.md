# Codebase Map

Guide to finding entry points and responsibilities of frequently used code. Intentionally does not inventory every small partial, simple model, or tiny component; follow relations/imports from the files named here for deeper detail.

App paths are relative to `<!-- FILL: app folder -->/`; `docs/` paths are relative to the repository root.

## Routing & Access

- <!-- FILL: route files per domain; access middleware; response envelope conventions -->

## Domains & Services

- **<!-- FILL: Domain -->:** `path/to/Service` — what it owns and how it relates to other services.

## HTTP & Interfaces

- <!-- FILL: controllers, endpoints, JS components -->

## Schema, Demo & Tests

- <!-- FILL: migrations convention, seeders (demo vs production), test layout -->

## Map Maintenance

Update this file in the SAME change that adds/removes a domain entry point or changes a core file's responsibility. Document responsibilities and relationships, not file lists.
