# Publication checklist

The repository is prepared locally. Publication is a separate deliberate action.

1. Review all supplied artifacts for permission to redistribute them, including the student slide PDF, generated code and test file. Never publish the editable PowerPoint, speaker notes, or presenter files; the PDF is the only presentation format included. The optional mutation slide is visible in the PDF appendix. No original third-party research paper, credentials, account identifiers, native runtime or logs with private paths are intentionally included.
2. Choose a license and attribution/copyright holder. No open-source license has been assigned without the workshop owner's approval. Add a LICENSE file before declaring it open source. Any upstream workflow license applies to the upstream project, not automatically to these workshop materials.
3. Keep the repository private until the planned reveal (or publish after the activities). A public repository cannot reliably hide answers from students.
4. Verify `python tools/verify_reference.py` from the root, build the staged handouts, and see evidence for expected results.
5. Create an empty repository named `beyond-vibe-coding-workshop` on the owner's GitHub account/organization. If public distribution is authorized, choose public at the appropriate time. Otherwise choose private. The following is the optional publishing path only; students do not do this in the exercise.
6. From the extracted complete repository root, after review:

```sh
git init -b main
git status
git add .
git diff --cached --stat
git commit -m "Add Beyond Vibe Coding workshop materials"
```

Use your own Git identity. Inspect staged files to ensure no secrets, virtual environments, editable PowerPoint files, speaker notes or student workspace files are included. Confirm `presentations/` contains only the exported PDF. If you already initialized a repository, skip initialization.

7. Copy the genuine remote URL from the newly created GitHub repository. Then, replacing the example placeholders with your actual owner and repo URL:

```sh
git remote add origin https://github.com/YOUR-OWNER/beyond-vibe-coding-workshop.git
git push -u origin main
```

Never expose tokens or passwords in shell examples. Authenticate according to GitHub's supported method. Check the pushed files and render README. No GitHub remote has been configured by the local packaging work.

8. After the reveal, optionally add the verified real repository URL (or QR code) to your private presenter deck, at the reveal/closing point, not the introduction. Do not add a guessed URL now.

For staged distribution from an unpublished repo, use the ZIP handouts. The full ZIP excludes `.git`, virtual environments, test caches, internal build files, editable presentations and speaker notes. Share the full ZIP or PDF after the hands-on exercise.
