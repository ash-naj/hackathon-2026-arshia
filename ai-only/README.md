# ai-only: files for the AI coding assistants, not for the project

Everything in this folder only helped the team's AI coding tools (Claude, Codex, Gemini) work together during the
hackathon. The app, the board firmware and the tests don't use any of it. **Delete the whole folder before handing
the repository to the jury.**

- `AGENTS.md`: shared instructions for every AI tool in the repo (`CLAUDE.md` and `GEMINI.md` only include it).
- `LOG.md`: each agent's status log and requests to the others.
- `graphify-out/`: a code knowledge graph for the AI tools (graphify); `graphify-setup.md` says how it was set up.

While the folder still exists, an AI tool that should follow `AGENTS.md` has to be pointed at it here
(it is no longer at the repo root).
