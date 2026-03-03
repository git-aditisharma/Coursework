# Encoding
This project simulates a real-world forensics tool which verifies the hash value of any selected file. It is based on the avalanche effect: even a minor change in the file like whitespace, letter change generates a completely different hash value that verifies the tempering of the file. 
![Python](https://img.shields.io/badge/Python-3.11.8-3776AB?style=flat&logo=python&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-Editor-007ACC?style=flat&logo=visualstudiocode&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-FF6F00?style=flat)

## Overview
This project demonstrates:
- SHA-256 hashing using Python's hashlib
- GUI design & development using tkinter
- Selection of file through fieldialog
- Chunked file reading for efficient processing of large files
- Hash comparison to discover if there is any tampering or alteration

## Learning Outcomes
- How crptographic hash functions work
- How SHA-256 can be used to detect file alteration
- Building basic Python GUI layout with Tkinter
- Verification of digital evidence in forensics space

## Features
- Any file type's SHA-256 hash computation
- No Commond Line Interface
- Bulk reading to facilitate large sized file in absence of storage issues
- Hash comparison with user-specified value in expected hash input field
- Pop up alert system when verifying the hash values

## Quick Start
```
git clone https://github.com/git-aditisharma/Digital-Evidence-Verification-Tool.git
cd Digital-Evidence-Verification-Tool
python hash_verifying.py
```

## Project Structure
```
Digital-Evidence-Verification-Tool/
├── README.md                # This file
├── LICENSE                  # MIT License
├── hash_verifying.py        # Main application script
└── outputs/                 # Screenshots of the GUI
    └── screenshot.png
```

## Working Mechanism of SHA-256 Hashing

Initially, compute_sha256() function is creating a new hashing object through hashlib. Then the function goes on to open the file in binary mode ("rb") so that the method can be applied consistently to files of any format like images, PDFs, or executables. Rather than loading the whole file into memory, the function loops through the file reading one 64KB chunk at a time which is not only a memory-saving technique but also a perfectly safe method for dealing with really large forsensic evidence files. The function call sha256_hash.ypdate(chunk) updates the hash with each successive block. Lastly, the file's fingerprint as a 64 characters long hexadecimal string is acquired by calling .hexdigest() after all the chunks have been processed.


## Access Control Mechanism

The function "verify_file" checks if the user selected file was modified or not by comparing the user given expected hash with its SHA-256 hash. Firstly, it receives the expected hash from the user using '.get()' and also removes any extra spaces using '.strip()'. Then it checks if a file was selected, and if so an error alert pops up. After that it checks if hash field is empty, and if so an error alert pops up. Now the function computes the actual hash of the file selected by the user (any file type) using 'compute_sha256()'. Finally, it compares the expected hash with the actual hash. Popup result appears if they match or they do not. 
```
def verify_file():
    expected_hash = expected_hash_entry.get().strip()

    if not selected_file_path:
        messagebox.showerror("Error", "Please select a file first.")
        return

    if not expected_hash:
        messagebox.showerror("Error", "Please enter the expected hash value.")
        return

    actual_hash = compute_sha256(selected_file_path)

    if actual_hash == expected_hash:
        messagebox.showinfo("Result", "Verification successful!\nFile is intact.")
    else:
        messagebox.showwarning("Result", "Verification failed!\nFile may have been modified.")
```

## Usage Instructions

- Step 1: Run the code in Virtual Studio Code; a window opens
- Step 2: Click 'Select File' button to browse and choose the designated evidence file
- Step 3: The selected file path appears in the label below the 'Select File' button
- Step 4: Type/Paste the known/expected SHA-256 hash of the file into the entry field
- Step 5: Click 'Verify File Integrity' Button
- Result: A popup appears stating if the file is intact or has been tempered with.

## Verification and Testing

**Case 1: File intact**
<img width="975" height="475" alt="image" src="https://github.com/user-attachments/assets/d2179549-1f25-48eb-9994-0f8e8889a922" />

**Case 2:Tempered file**
<img width="975" height="623" alt="image" src="https://github.com/user-attachments/assets/088c46ff-ac8f-4238-a9ad-5b75b5d51c12" />

**Case 3: Large Binary File**
<img width="975" height="570" alt="image" src="https://github.com/user-attachments/assets/b437b2db-abcd-4a4d-8252-f5ce73e33c23" />

**Case 4: No file selected**
<img width="938" height="460" alt="image" src="https://github.com/user-attachments/assets/3c70164e-6ad5-4f44-a74e-879cc1a26d66" />

**Case 5: Empty input field**
<img width="975" height="543" alt="image" src="https://github.com/user-attachments/assets/038ea6c7-bc10-4eff-891d-ab6b560fc96f" />

**Case 6: Whitespace in Input**
<img width="975" height="468" alt="image" src="https://github.com/user-attachments/assets/7faf5e3d-8c5f-4bee-9c1a-16b7b9d5cd13" />


## Key Findings

| Case               | Input Condition   | Result                |
|--------------------|-------------------|-----------------------|
| Correct hash       | File unmodified   | Verfication Successful|
| Incorrect hash     | File tampered     | Verification failed   |
| Large binary file  | File unmodified   | Verfication Successful|
| No file            | File not selected | Error message         |
| Empty hash         | Blank hash field  | Error message         |
| Whitespace         | Gaps in hash      | Error message         |

SHA-256 generates a unnique fingerprint for every file and even a single byte chnage produces a completely different hash, and '.strip()' is crucial for preventing false negative from whitespace.


## Documentation

- evidence_verifying.py is the complete self-contained script
- README.md is the guide and output for GUI screenshots

## Troubleshooting

If 'tkinter' is not found on some linux systems tkinter is not bundled with Python, install it with:
```
sudo apt-get install python3-tk
```
If hash always mismatches in every attempt, make sure there are no extra spaces ow newline characters in the expected hash field. The '.strip()' in the code handles trailing whitespace but double check the copy-paste from terminals which can sometimes include a newline.
If large files are computed slowly, it is expected for very large files (multi-GB forensic images). The 64KB chunk size balances speed and memory usage.


## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


## Author
Aditi Sharma - Project development and implementation

## References

- Python Software Foundation. *hashlib — Secure hashes and message digests.* https://docs.python.org/3/library/hashlib.html
- Python Software Foundation. *tkinter — Python interface to Tcl/Tk.* https://docs.python.org/3/library/tkinter.html

Last Updated: February 2026
















