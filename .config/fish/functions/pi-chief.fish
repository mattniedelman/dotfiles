function pi-chief --description 'Resume the Chief session with the Plannotator Inbox tool on (this process only)'
    # Scoped to this command; the pi wrapper still sets the AWS profile.
    set -lx PLANNOTATOR_INBOX_TOOL 1
    pi --session /home/matt-niedelman/.pi/agent/sessions/--home-matt-niedelman-projects--/2026-12-02T20-57-02-203Z_01a2388b-e5fa-73b2-ad38-00116cb66d4b.jsonl
end
