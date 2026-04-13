# ilmt-redact
IBM License Metric Tool (ILMT) is a proprietary license control tool from IBM that is compulsory to use for those IBM customers that use sub capacity licensing. The audit snapshot files generated from the tool are used by IBM and/or license auditors to verify license position and compliance status. These audit snapshots are .zip files that contain a bunch of .csv-files. For businesses concerned with privacy, you most likely don't want to share sensitive information like internal IP addresses and computer names and host server names. 
This python script automatically redacts all IP addresses from the csv files in nested folders, as well as mask the server and computer names. 

#how to run the script
How this works for a beginner:

Pre-reqs: Uses pandas (python pip install pandas)
You must first change the input_directory variable at the top to point to your folder (edit the file in text editor and change the variable).
Unzip all the audit snapshot files and place them inside the folder.
From command line (shell): python redact_csv.py

#about the code
- os.walk: This is a built-in "crawler." It looks at a folder, then looks at every subfolder inside it, finding every file for you.
- df.apply(get_masked_name): Instead of a complex loop, we tell Pandas to "apply" our naming function to every row in that column.
- The Mapping Logic: We use a dictionary (name_map). If the script sees "Server-Alpha" for the first time, it assigns it ID_0001. If it sees "Server-Alpha" again in a different file, it remembers and uses ID_0001 again. This maintains your data integrity.
- os.path.relpath: This ensures that if your file was in Folder A/Subfolder B, the redacted version ends up in redacted_output/Folder A/Subfolder B.

A few tips before you run it:
- Case Sensitivity: In Python, "IP Address" is different from "ip address". Ensure the column names in the script match your CSV headers exactly.
- Backup: Even though this script saves to a new folder (redacted_output), always keep a backup of your original data elsewhere.
- Missing Columns: I added if col in df.columns checks, so the script won't crash if one of your CSVs happens to be missing one of those columns.
