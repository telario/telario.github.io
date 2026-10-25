---
layout: "post"
title: "Saving is more than downloading a file."
description: "Originals, copies, SQLite integrity and reopening: assessing experimental .bmpr saving without confusing a successful download with certified compatibility."
lang: "en"
chapter: 4
author: "Antonio Trento"
date: "2026-10-24 09:00:00 +0200"
permalink: "/en/blog/saving-is-more-than-downloading/"
alt: "/it/blog/salvare-non-e-solo-scaricare/"
image: /assets/images/blog/saving-1600.webp
image_small: /assets/images/blog/saving-800.webp
image_alt: "A protected original beside a verified working copy."
---

The Save button sounds like a simple promise. You changed something, pressed it, and received a file. In practice, the word contains at least three questions: does the result preserve the data, is its format consistent, and will the receiving application interpret the changes correctly? A successful download answers only the most visible part. The browser notification is reassuring, but it has not read every intention of the original editor.

In Telario, `.bmpr` saving is experimental. That wording is explicit because the project can read and edit many elements without having certified reopening in Balsamiq for every operation and version. The writer tries to preserve unchanged information, works on an in-memory copy, and checks SQLite integrity. These are concrete precautions. They should neither be dismissed nor mistaken for a broader guarantee.

This article explains how to assess the result without turning every trial into bureaucracy. The objective is avoiding confidence disproportionate to the evidence produced by an easy gesture. The practical rule is short: keep the original, choose an output for the next task, and check the copy where it will actually be used. The remaining detail makes that rule specific enough to guide a useful decision when the document matters to other people as well as to you.

## 1. The original is a return point

Keeping the source file lets you return to the received state. That is not a declaration of distrust towards every editor. It is a reference when comparing proposals, investigating differences, or identifying the revision that introduced a change. Replacing the only available copy can remove the context needed to evaluate even a small edit.

Telario does not automatically overwrite the selected document. Saving prepares a downloaded copy. Naming and destination still matter: a user can choose a confusing folder or manually replace an existing file. Cautious application behaviour does not remove every possible ambiguity in the filesystem. Keeping an unmistakably named original makes the return point visible outside the browser too.

For an initial trial, work from a copy of the received file and use a distinct name for each meaningful output. There is no need to number every drag gesture, but distinguish input, proposal, and verified result. Those are working states rather than merely different filenames. Someone else should be able to identify the reference without asking which of five “final” versions was actually the original. A small naming convention is useful precisely because it supports comparison later, when your memory of the session is no longer fresh and another person needs to understand what happened.

## 2. Saving without edits has a strong criterion

With no changes, the writer returns the original bytes. That is more precise than a general claim of equivalent reconstruction. It does not create a fresh database merely to resave what it read. Byte-for-byte identity gives a testable criterion: output should match input, rather than only appearing to open the same way in the editor.

Do not extend this property beyond its scope. After edits, bytes must change, so the criterion changes too. Verification then concerns updated data, retained resources, and database structure. Confusing the two cases either demands an impossible identity or accepts evidence weaker than the claim being evaluated. The correct comparison depends on whether writing was necessary at all.

The unchanged case can be tested with synthetic documents and automated comparisons. On a real file, it helps check reading and downloading but says nothing conclusive about added pages, resized groups, or altered text. Each operation introduces a specific question. A useful validation plan reuses established evidence and adds checks where behaviour changes. One successful no-edit download is a baseline, not permission to assume every editing path has the same properties. Being precise about that boundary makes the strong guarantee genuinely useful instead of allowing it to become misleading through careless generalisation.

## 3. Changed projects are written to an in-memory copy

When changes exist, Telario opens a copy of the original database in memory. The writer updates affected page rows rather than indiscriminately rebuilding every table and resource from the interface model. That matters because the editor understands only a subset of the structures an archive may contain. Rebuilding solely from visible controls could discard information the application did not know how to display.

Changes are applied in a transaction. Revision information is updated according to expected fields, and an integrity check runs. Only after writing and verification does the copy become a download candidate. The file selected at opening remains the reference, not the direct target of every canvas gesture. The distinction reduces the surface of changes and supports comparison against a stable source.

A transaction helps keep the database operation consistent; it does not interpret every graphical meaning of a control. It can write a value correctly that another program handles through more complex conventions. Writer design and destination-application reopening are therefore complementary. One constrains how data changes; the other observes how the result is consumed. Neither should be sold as a complete replacement for the other. Understanding that separation helps users appreciate the precautions already implemented while still taking the remaining compatibility checks seriously.

## 4. Unknown-field preservation is a compatibility choice

A partial interpreter should be cautious about what it does not understand. Telario keeps raw data and unchanged fields instead of treating the interface model as the project’s only legitimate content. Resources, comments, and other tables are not automatically reconstructed merely because a label changed on one page. Local editing capability should not define the entire vocabulary allowed to survive in the archive.

This reduces indirect deletion risk. An advanced property the renderer ignores may still matter to the original editor. Not using it locally does not make it disposable. The writer must separate the requested change from surrounding context that should pass through without reinterpretation. That is particularly important for archives containing metadata or control features outside the app’s current scope.

Preservation needs targeted comparisons. A saved archive may open and still have lost a detail invisible on the page chosen for inspection. Checking unrelated resources and fields measures something different from opening success. Synthetic tests can insert recognisable unknown data and verify that it survives. A small sample designed around this question may provide more useful evidence than a general visual review of many screens. The test should establish which information was intended to change and which information was intentionally left alone, then compare both sides of that boundary.

## 5. SQLite integrity is not functional identity

`PRAGMA integrity_check` checks SQLite database consistency. A positive result matters: the container should be readable and internally valid. The check does not understand every `.bmpr` convention or every Balsamiq version’s application rules. Container validity cannot automatically certify the meaning of each resource or the behaviour of the program receiving it.

The distinction is familiar elsewhere. A formally valid file can hold a relationship unexpected by its consumer. Correctly encoded text can occupy the wrong field. Structural checking covers one level; application verification covers another. There is no need to devalue the first to recognise the continued importance of the second. Reliable workflows often depend on several independent checks precisely because no single layer knows everything.

Communication should therefore remain precise: the writer performs an integrity check, while destination reopening is not yet certified for every case. That is less spectacular than “perfectly compatible saving,” but it supports a better decision. A useful promise says what was checked and where evidence ends, particularly when the output may enter a shared workflow and become another person’s reference. Users can then choose a proportionate trial instead of assuming either complete danger or complete safety based on one technical term whose scope they were never told.

## 6. Thumbnails can describe an older revision

Embedded thumbnails are preserved rather than regenerated. After an edit, a program displaying that preview may show an earlier screen. This can create an apparent contradiction: page data changed, but its summary image did not. A thumbnail alone is therefore insufficient evidence about the saved page’s actual content.

When checking a copy, open the page itself in the destination application and inspect the edited detail. Do not stop at a project gallery or preview list. If an updated image is needed with the archive, produce it separately and identify its revision. An internal thumbnail does not remove the need for a reliable shared view when discussing the proposal with someone else.

The limitation shows why an archive can contain multiple representations of the same work. Editable data, previews, and metadata may have different update paths. A cautious writer preserves structures it cannot regenerate correctly, but should also declare the visible consequence. Preservation is an integrity choice, not a promise to update every secondary representation. Final checking should consider how recipients will actually use the file, including previews that could confuse them. A clear handoff note can prevent an old thumbnail from becoming evidence in a conversation about whether the new text was really saved.

## 7. Adding a page differs from changing a word

Editing an existing page can reuse an established structure. Adding a page requires creating rows with values required by the archive schema. Unknown mandatory columns can cause the writer to refuse saving rather than invent data. That is a deliberate failure boundary, protecting the document from an unjustified reconstruction.

Tests should therefore distinguish text edits, position changes, new pages, and deleted or restored pages. Saying “writing works” after changing one label is too broad. Different operation classes exercise different paths even when they look equally simple in the interface. The number of clicks is not a reliable measure of structural complexity or compatibility risk.

If writing is refused, preserve the open working context and consider an export suitable for the task. There is no need to insist on the original format when an image of a proposal is sufficient. Structural changes intended for the author should be checked in the original application. An explicit boundary is preferable to a successful download constructed by guessing requirements the implementation does not understand. The absence of an output can be correct behaviour. What matters is that the app communicates the problem clearly and leaves a practical route to preserve useful work without pretending the requested archive operation was safely completed.

## 8. Eight checks, from observation to delivery

### Open and observe before changing anything

Choose a familiar page and inspect essential content. Record differences already present before writing. This baseline matters: a rendering approximation visible at opening cannot later be attributed to saving merely because you noticed it afterwards. A valid comparison identifies where a discrepancy begins instead of assigning every later discovery to the most recent action.

Do not edit the document to make the comparison look nicer. Keep the received state and identify recognisable text, geometry, and a resource. A useful reference may be a current image from the author or a view in the original application. If no trustworthy comparison exists, say so. The trial remains useful, but its conclusion is narrower: the editor displays a page, not necessarily a faithful reproduction of it. This avoids building all subsequent checks on an untested first assumption. Honest baselines are especially important for partially supported controls, where appearance may already differ before the writer has performed any work.

### Download without changes

The result should match the input bytes. Give the copy a distinct name and use an appropriate comparison. Visual opening can check another aspect of the route, but does not replace the stronger exact-identity property expected here. Match the verification method to the promise being assessed rather than settling for whichever check is easiest to perform.

This also teaches the browser’s download behaviour: where the file goes, which name it suggests, and how to avoid manually replacing the original. These details sit outside the writer but inside the real user workflow. A technically correct result in the wrong folder can become another blocker. Before editing, ensure you can identify input and output reliably. Later comparisons should not depend on remembering which file was selected during the last attempt. Naming and placement do not prove format correctness, but they make format checks possible without introducing a separate version-selection mistake into the experiment.

### Change one recognisable word

Choose simple text and replace it with something unmistakably different. Save a copy, reopen it, and inspect that location. Where possible, repeat in the destination application. Also check a neighbouring element that should remain unchanged. Correctness involves more than finding the new word somewhere in the output; it includes preserving context around the intended change.

A minimal edit makes differences easier to attribute. Changing text, geometry, pages, and resources simultaneously can require many later experiments to isolate a fault. Extend the case after the first controlled result. Record the action and criterion observed. “New text present, neighbouring text unchanged, page opens” is concrete. “Seems fine” may be true, but leaves little evidence for someone repeating the trial elsewhere. The objective is not a long report. It is a short explanation of what was deliberately tested, what the output showed, and which questions remain outside that particular result.

### Move and resize a simple control

Geometry deserves its own comparison. Select a simple control, visibly change position and dimensions, then inspect the reopened copy. Compare coordinates and extent rather than relying solely on overall resemblance. A small difference may matter when geometry is precisely the subject of the operation. Make the expected transformation clear before evaluating the outcome.

Observe internal content too, including text wrapping. System fonts can create visual differences from the original reference, but interpret those differences accurately. Separate stored dimensions from text rendering. A problem already visible on the canvas did not originate only in writing. A difference appearing after reopening elsewhere raises a different compatibility question. One gesture can cross model, rendering, and writing layers; before-and-after comparison helps avoid confusing them. When reporting an issue, include the smallest transformation that reveals it. “Resize this control from this extent to that extent” is a more actionable description than “the whole page looks slightly wrong after saving.”

### Treat a group as a block

Groups move and resize as units; individual children are not editable through the interface. A test should observe the block and relationships between its elements rather than search for commands the app does not provide. Use synthetic data or a group whose content can be compared without exposing private information.

Pay particular attention to reopening. A rectangle in the correct position does not prove that all internal details are interpreted identically by the receiving program. Compare several recognisable elements and preserve the initial reference. If the result is uncertain, limit the workflow to inspection or an image proposal. Resized groups are among the cases requiring manual checking in the original workflow. This is not vague caution: it concerns a specific structure and an operation involving more complex geometric relationships than one standalone control. Clear scope lets a user continue with a useful partial result without misrepresenting an unresolved group-editing case as fully validated compatibility.

### Add, delete, and restore pages separately

These operations deserve distinct trials. Check the list, names, content, and state after reopening. A new page is not validated merely because it appears in the session menu. The important result is the saved copy and how the destination application recognises its structure. Interface success and archive-writing success happen at different points.

If the writer refuses a schema, do not bypass the error by editing unknown mandatory fields without understanding them. Refusal preserves a useful boundary. Report the operation and minimal observed structure while keeping business content private. A synthetic fixture with an unknown required column can test refusal. Not every test should demonstrate success: some should establish that software stops at the correct point, leaves the original available, and explains why available information is insufficient. Correct failure behaviour is part of data preservation, especially in an interpreter that must avoid inventing values merely to satisfy a desire to produce a downloadable file.

### Check what you did not touch

A correct edit should not remove unrelated resources. Choose recognisable controls, images, or fields away from the edited area and compare them in the copy. Automated tests can use raw data for a more precise criterion than visual impression. Manual checks should still use concrete references rather than a general sense that the page looks similar.

This matters especially for a partial interpreter. The writer may correctly preserve content the renderer does not display, so a screenshot cannot establish its survival. Where possible, separate structural and visual comparison. Each can detect problems invisible to the other. A complete trial does not need one universal definition of integrity; it needs clarity about the aspect under inspection. This helps assess mixed results, such as a consistent database with one unresolved application-specific detail. It also prevents a visual improvement from concealing unrelated metadata loss, or an unchanged metadata comparison from being mistaken for proof that every control still renders as intended.

### Reopen before presenting a copy as ready

Before presenting a copy as shared working material, open it in the recipient’s context. If that is impossible, declare the limit and keep a readable export for discussing the proposal. Do not transfer an incomplete experiment under a label of guaranteed compatibility. Filename and accompanying note should reflect the actual verification state.

The recipient should know what changed, which tool produced it, and what was checked. A minimal correction needs only a few lines; structural work may need a more detailed comparison. Documentation should be proportionate, but provenance should not disappear. Telario aims to remove an access blocker. Its usefulness grows when the resulting handoff does not create a new trust blocker. An explained copy is easier to adopt, reject, or correct without reconstructing the session that produced it. The right outcome is not simply that a file has arrived. It is that the next person understands how much confidence to place in it and what action can safely follow.

## 9. When exporting is more appropriate than saving

An image may be the right handoff for showing a proposal. Markdown may be enough for recovering text. JSON offers a useful observation point for structure. Not every task requires returning an editable archive in the original format. Choosing a simpler output can avoid a writing validation that adds no value to the immediate objective.

Mermaid and draw.io need different caution: connections are inferred and require review. They are not universal substitutes for `.bmpr` saving, but attempts to carry an approximate structure into another environment. The next task remains the criterion. Someone approving wording needs a readable view; someone continuing the editing may need a verified modified project.

Output selection is technical communication. An export should not promise more information than it contains. PNG preserves an appearance, not all editable properties. JSON exposes data but does not automatically replace the application rules of an editor. A `.bmpr` copy attempts to preserve the project and needs the checks described above. Distinguishing objectives makes the software less stressful and expectations more accurate. It also prevents unnecessary use of an experimental path when a well-checked image would answer the question more directly and be easier for the recipient to inspect.

## 10. Keep the trial short and repeatable

A first session can follow four stages: demo, familiar document, minimal edit, and result comparison. Define success before starting. If the objective is reading pages, the conclusion does not need to include saving readiness for the whole team. If the objective is returning an edited copy, reopening and unchanged-content checks belong in the trial.

Record the build version, operation type, and result. There is no need for a formal transcript. A short note may be enough to repeat the test or report an anomaly. When a problem appears, seek the smallest synthetic example. Reducing context helps diagnosis and avoids making a private archive the price of obtaining assistance. The example should preserve the technical question while removing unrelated business information.

The project’s [validation document](https://github.com/telario/telario/blob/main/VALIDAZIONE.md) collects results and limits. [Compatibility information](/en/compatibility/) presents the user-facing scope. Neither replaces checking your document and the application receiving it. They help decide where to focus rather than repeating everything indiscriminately or assuming nothing needs checking. Good documentation narrows the next experiment. It does not claim authority over evidence that has not been gathered in the environment where the result will actually matter.

## 11. Confidence grows in layers

Confidence in page readability does not establish resized-group writing. A byte comparison without edits does not establish new-page creation. Database integrity does not complete destination-application reopening. These statements do not contradict one another. They describe different levels of evidence, each useful when tied to the question it can answer.

A first working version should be able to say where it stands. Telario provides useful tools and concrete checks while keeping experimental saving explicit. Prudence does not make the project less interesting. For people working with real documents, knowing a limitation before delivery is often worth more than a brilliant promise discovered to be fragile afterwards.

Start with the [local guide](/en/get-started/), use the demo, then a copy of a familiar document. Preserve the original, inspect the result, and choose the format matching your need. The Save button remains short. The confidence attached to it should be precise enough to identify what it means at that moment, for that file, and for the work that follows. That precision makes the application useful without asking it to claim more maturity than its current evidence supports.

## 12. Preserve evidence before repeating a failure

When a copy looks different, the immediate impulse may be to repeat the operation. First retain the minimum information needed to understand the case: input, action, output, and observed discrepancy. This does not mean publishing everything. It means avoiding local overwriting of the only situation that made the issue reproducible.

For text problems, identify the field and unexpected result. For geometry, distinguish position, extent, and internal behaviour. For a page, inspect its name, presence in the list, and content. The description should support an initial hypothesis without requiring the whole archive. “Saving is broken” communicates urgency; a precise comparison gives investigation a starting point.

Then try reproducing with the demo or synthetic data. Failure to reproduce may suggest a relevant structure in the real document, but sharing that document remains a separate decision. Do not upload business files to a public issue simply because the problem is frustrating. A useful technical report can begin with properties, counts, and action sequences while leaving customer names and content out. Careful reporting is not an obstacle to debugging. It is a way to preserve the actual question long enough for someone else to investigate it accurately.

## 13. Downloads do not remove revision ambiguity

A correct copy can still be the wrong copy for a handoff. You may have opened an older revision, missed a change agreed elsewhere, or exported a different page from the one under discussion. Database integrity cannot resolve these organisational ambiguities. Verification should therefore include document provenance, not just writer behaviour.

Before sending output, compare the input with the team’s shared reference. Identify when you received it and what change you applied. Call a local proposal a proposal. Precise naming prevents an experimental copy being interpreted as a newly approved original. Folders and messages become the effective versioning system when no dedicated system exists, so their clarity has real consequences.

The same applies to synchronised folders. Telario does not manage concurrency or Dropbox updates. A download is a new file, not a shared transaction with every collaborator. If somebody changes the project meanwhile, the work needs an explicit comparison or integration decision. Local saving reduces dependency on the author’s tool without removing the need for a common revision rule. That distinction keeps independence useful rather than allowing it to become a collection of incompatible copies, each confidently described as the latest version by the person who happened to produce it.

## 14. Memory, time, and knowing when to stop

A stopping criterion helps technical trials. When a result differs from expectation, avoid accumulating more edits before understanding it. Continuing can mix several problems and obscure the sequence. Return to the reference, isolate the operation, and repeat only what is necessary. This turns a confused session into an inspectable case without requiring specialised equipment or a heavyweight procedure.

Long sessions make small edits easy to accumulate: a word, a position, a new page. Each can feel too minor to justify a pause, yet together they may represent enough work to make losing the tab expensive. Choose preservation points based on the whole result, not the size of the last gesture. A complete proposal or checked page is a sensible moment to save a useful output.

Verify that the download exists and opens before closing. You need not create a new copy for every action, but know which result you could reconstruct if the session ended now. That makes the absence of persistent autosave concrete and avoids assigning recovery powers to undo history. If the task exceeds the app’s scope, stopping is a sound technical decision. An annotated view, a precise request to the author, or the original program may be the appropriate next tool.

Telario was built to unblock work, not to force every possible activity through one application. Its usefulness is measured by the quality of the next step, including recognising when another check or tool is required. Saving is successful when the resulting confidence matches the evidence and the recipient can continue without inheriting an unexplained risk. That is a more useful finish than a downloaded filename alone, and a much better reason to trust a small tool with a carefully defined job.
