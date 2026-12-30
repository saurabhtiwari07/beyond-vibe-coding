# Publication checklist

The workshop repository is already hosted at <https://github.com/saurabhtiwari07/beyond-vibe-coding>. Updates should preserve its Git history and the approved test/implementation artifacts.

1. Review redistributable materials. Publish only the slide PDF, never the editable PowerPoint, speaker notes or presenter files. Do not include credentials, virtual environments, personal IDE settings or private logs.
2. No public license has been assigned. Agree on licensing with the repository owner before adding any LICENSE file or declaring these particular workshop materials open source. The upstream workflow license is separate.
3. The repository is public. Use the slide 3 QR and link only after the first solutions are saved, and remind students to avoid looking at reference answers before their own attempt. A public repository cannot technically hide later exercises.
4. Run `python tools/verify_reference.py` and review the README links, the PDF and the canonical hashes in [../evidence/README.md](../evidence/README.md). Do not regenerate or reformat approved tests or reference code.
5. Work in the existing clone. Confirm the remote URL, current branch, repository status, authenticated GitHub account and repository-local author identity. Fetch and check for changes before updating. Do not initialize the repository again, force-push, bypass protection, or overwrite unrelated work.
6. Review the exact staged differences, including exclusions. Commit only the authorized workshop update. Push to the default branch if permitted and authorized; use a pull request if required. Check published files, PDF and README after the push.
7. Keep the editable deck and speaker notes privately; verify the published PDF contains slides only. Use the same repository URL for all student exercises, rather than separate ZIP handouts.
