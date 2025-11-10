Test case 1: File/Folder InclusionVerify single file inclusion 

Priority: High

Steps:
1. Select one file (e.g., test.txt).
2. Choose archive format (.zip).
3. Start compression.Archive contains only the selected file; no extras. Extract and confirm contents match original.

Expected Result:
Archive contains only the selected file; no extras. Extract and confirm contents match original.


Test case 2: File/Folder InclusionVerify folder with subfolders 

Priority: High

Steps:
1. Select folder with nested dirs/files.
2. Compress to .7z.
3. Extract archive using other tools with same functionality, or use that tool to extract.

Expected Result:
All files/subfolders preserved with correct structure/permissions; no corruption.

Test case 3: Archive Creation & FormatCreate .zip archive

Priority: High

Steps:
1. Select files.
2. Select .zip format.
3. Set output path.
4. Compress.

Expected Result:
.zip file created at specified path; size < original; extractable via tool/OS.


Test case 4: Archive Creation & FormatSwitch to .7z with password

Priority: Medium

Steps:
1. Select files.
2. Choose .7z + encryption.
3. Enter password.
4. Compress.

Expected Result:
Encrypted .7z created; requires password to extract; contents intact.


Test case 5: UI BehaviorProgress bar during compression

Priority: High

Steps:
1. Select large folder (~200MB).
2. Start process.
Progress bar updates smoothly (e.g., 0-100%); accurate file count/percentage; UI responsive (can minimize/resize window).

Test case 6: UI BehaviorCompletion dialog

Priority: High

Steps:
1. Complete small archive.
2. Observe end state.
Dialog shows "Success" with archive path/size; option to open/extract; no hangs.


Test case 7: Large/Protected FilesCompress large file (>100MB)

Priority: Medium

Steps:
1. Select 500MB video.
2. Compress to .zip.
Archive created without crash; progress accurate; file playable post-extract.


Test case 8: Large/Protected FilesInclude read-only file

Priority: Medium

Steps:
1. Set file to read-only.
2. Select and compress. Archive includes file; permissions preserved on extract; no errors.


Test case 9: Error HandlingInvalid input (non-existent file)

Priority: High

Steps:
1. Select deleted/missing file.
2. Attempt compress.Error dialog: "File not found"; process aborts gracefully; no app crash.


Test case 10: Error HandlingPermission denied (locked folder)

Priority: High

Steps:
1. Run as non-admin.
2. Select protected system folder.Warning: "Access denied"; skips problematic files or aborts; logs details.

Test case 11: Error HandlingInvalid format/output path

Priority: Medium

Steps:
1. Enter invalid path (e.g., no write perms).
2. Start compress.Error: "Invalid path/permission"; no partial archive created.


Test case 11: Cancel during compression progress.

Priority: High

Steps:
1. Select large folder (~200MB).
2. Start process.
3. Hit Cancel compression mid-progress.

Expected Result:
A popup dialog appears, asking for confirmation to cancel compression.
Progress bar resets to 0%; no partial file created; UI responsive.


Test case 12: Pause during compression progress

Priority: High

Steps:
1. Select large folder (~200MB).
2. Start process.
3. Hit Pause compression mid-progress.

Expected Result:
Progress bar pauses at current percentage; no new partial file created; UI responsive.

4. Hit Resume compression mid-progress.

Expected Result:
Progress bar resumes at current percentage; UI responsive, compression done, files intact.

---------------------

Pass/Fail Criteria

Pass: All high-priority cases succeed; 80%+ overall.
Fail: Crashes, data loss, or unhandled errors.
Edge Cases: Test cancel mid-process (progress resets, no partial file); multi-select drag-drop; resume interrupted compression (if supported).



