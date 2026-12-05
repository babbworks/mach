# Mach guide

Start with the [README](../README.md) for installation and workspace setup. The [command reference](COMMANDS.md) lists all commands and options.

Use `mach setup` to configure a workspace. Use `mach worktree --help` for creating, describing and handing off Git worktrees. The companion machine-flows repository provides worktree coordination scripts and an empty repository register.

Use `mach repos status` to inspect registered repositories, `mach note` for capture, and `mach run` to route a task. Use `mach publish` to preview and scan a filtered export before applying it. Consult each command's `--help` for details.

The optional Drafts hub generator uses `config/drafts/mach.json` and workspace templates. The `config/systemd` files are examples; no services or timers are enabled automatically.
