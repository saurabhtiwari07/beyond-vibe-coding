# Packaging verification — single-repository edition

The workshop is delivered through one GitHub repository. The original staged handout packaging was superseded; exercises now share a single download and student guide.

- The canonical test suite, supplied first-prompt and AI-DLC implementations, RED stub, approved requirements and reference verification script retain the bytes from the initial repository package.
- The private presentation retains all 11 slides and speaker notes. The student PDF contains 11 slides, with the single repository link and QR code on slide 3, historical and replay results distinguished on slide 10, and the optional mutation appendix on slide 11. The QR decodes to the intended repository URL, which is also clickable in the PDF. The other nine slide images match the prior PDF export pixel for pixel. Speaker notes, editable presentation files and embedded attachments are excluded from the student package.
- The published initial repository was reported verified by its maintainer. This updated package is prepared for a subsequent commit; it does not itself change GitHub.
- Local relative Markdown links, file integrity, and all five reference runs were checked in the revised package. Python 3.12.16 with pytest 9.2.0 reproduced 21 passed/52 failed (packaged first prompt), 2/71 (RED), 73/0 (GREEN), 66/7 (mutant), and 73/0 (restored GREEN). Hash verification confirms preservation of the canonical test suite and reference files.
- The repository ZIP contains the PDF, exercises, guidance, evidence and local verifier, but no .git, environment folders, caches, editable PowerPoint or separate staged handout ZIPs.

## Limits

Windows and macOS setup commands were reviewed but not run on those systems in this preparation environment. Live AI generation, native AI-DLC installation/authentication, and cloud account limits were not retested. The manual route and clearly labelled local reference replay are available. The historical rehearsal first-prompt result was 20/53; the packaged replay is 21/52, and the cause of that difference is unconfirmed. The public repository does not technically conceal the answers before the facilitator's reveal. No public license has been assigned. Passing tests does not establish complete correctness or quantitative code coverage.
