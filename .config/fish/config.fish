# ============================================================================
# Fish Shell Configuration
# ============================================================================
# Refactored for performance, best practices, and maintainability
# See: https://fishshell.com/docs/current/

# ============================================================================
# Environment Variables (applies to all shells)
# ============================================================================
set -gx EDITOR nvim
set -gx SUDO_EDITOR ~/.local/bin/sudoedit-nvim
set -gx DIRENV_LOG_FORMAT ""
set -gx VIRTUAL_ENV_DISABLE_PROMPT true
set -gx LC_COLLATE C
set -gx RIPGREP_CONFIG_PATH ~/.ripgreprc
set -gx AST_GREP_CONFIG $HOME/.config/ast-grep/sgconfig.yml


# Note, this is for a local instance of obsidian
# set OBSIDIAN_REST_API_KEY in ~/.config/fish/local.fish (not version controlled)

# Gas Town
set -gx GT_TOWN_ROOT ~/gt

# SSH Agent - prefer 1Password, fallback to system agent
if test -S ~/.1password/agent.sock
    set -gx SSH_AUTH_SOCK ~/.1password/agent.sock
else if not set -q SSH_AUTH_SOCK
    echo "Warning: No SSH agent found" >&2
end

# ============================================================================
# PATH Setup (applies to all shells)
# ============================================================================
# Collect all paths to add, filtering out non-existent directories
set -l valid_paths

# Standard user paths
# Note: ~/.cargo/bin is omitted here -- mise manages rust and adds it via RUSTUP_TOOLCHAIN
for p in $HOME/bin $HOME/.krew/bin $HOME/.local/bin $HOME/.kubescape/bin $HOME/.toolhive/bin
    test -d $p; and set -a valid_paths $p
end

# Go paths (set by mise) - check they're not empty and exist
for p in $GOROOT/bin $GOPATH/bin $GOBIN
    test -n "$p"; and test -d "$p"; and set -a valid_paths $p
end

# Add all valid paths in a single call for better performance
test (count $valid_paths) -gt 0; and fish_add_path --path $valid_paths

# ============================================================================
# Interactive Session Setup
# ============================================================================
if status is-interactive
    # Suppress greeting
    set -g fish_greeting ""

    # ========================================================================
    # Tool Initialization
    # ========================================================================

    # Mise (development environment manager)
    command -q mise; and mise activate fish | source

    # Auto-start herdr in Ghostty only (after mise so the correct version is used)
    if set -q GHOSTTY_RESOURCES_DIR; and not set -q HERDR_ENV; and command -q herdr
        exec herdr
    end

    # Oh My Posh prompt
    command -q oh-my-posh; and oh-my-posh init fish --config ~/.config/ohmyposh/claude.json | source

    # Atuin (shell history sync)
    # --disable-up-arrow: Fish 4.x removed `bind -k` syntax that atuin uses for up-arrow
    command -q atuin; and atuin init fish --disable-up-arrow | source

    # TV (version manager)
    command -q tv; and tv init fish | source

    # Direnv (directory-specific environment variables)
    command -q direnv; and direnv hook fish | source

    # ========================================================================
    # Key Bindings
    # ========================================================================
    # Override TV's Ctrl+R binding to use Atuin instead
    if command -q atuin
        bind \cr _atuin_search
        bind -M insert \cr _atuin_search 2>/dev/null
        # Up arrow binding for atuin (Fish 4.x syntax - no -k flag)
        bind up _atuin_bind_up
        bind \eOA _atuin_bind_up # Up arrow escape sequence (some terminals)
        bind \e\[A _atuin_bind_up # Up arrow escape sequence (other terminals)
        bind -M insert up _atuin_bind_up 2>/dev/null
        bind -M insert \eOA _atuin_bind_up 2>/dev/null
        bind -M insert \e\[A _atuin_bind_up 2>/dev/null
    end

    # Load Additional Configuration
    # ========================================================================

    # Aliases (separated for better organization)
    test -f ~/.config/fish/aliases.fish; and source ~/.config/fish/aliases.fish

    # Abbreviations (built-in Fish feature)
    test -f ~/.config/fish/abbreviations.fish; and source ~/.config/fish/abbreviations.fish

    # Machine-specific settings (not version controlled)
    test -f ~/.config/fish/local.fish; and source ~/.config/fish/local.fish
end

# strix
fish_add_path $HOME/.strix/bin

# sparkrun tab-completion
# Cache to an autoloaded completions file instead of regenerating on every
# shell (the live probe cost ~385ms of Python cold-start per startup).
# Fish autoloads completions/sparkrun.fish on demand; regenerate only when the
# binary is newer than the cached file.
set -l spark_comp ~/.config/fish/completions/sparkrun.fish
if command -q sparkrun; and test (command -v sparkrun) -nt $spark_comp
    _SPARKRUN_COMPLETE=fish_source sparkrun >$spark_comp 2>/dev/null
end
fish_add_path "/home/matt-niedelman/.codeaf/bin" # codeaf installer
