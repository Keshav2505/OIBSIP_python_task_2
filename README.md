# OIBSIP_python_task_2
How It Works
1️⃣ Password Length Validation

Accepts length between 4 and 128

Ensures valid numeric input using try-except

2️⃣ Character Selection Options

User can choose:

🔤 Letters (A–Z, a–z)

🔢 Numbers (0–9)

🔣 Symbols (!@#$%^&* etc.)

At least one character type must be selected.

3️⃣ Exclude Specific Characters

Users can exclude confusing characters like:

0 O l 1


This improves readability and usability.

4️⃣ Strong Password Logic

The generator ensures:

At least one character from each selected type

Randomized character order

Fully shuffled output

5️⃣ Clipboard Support (Optional)

If pyperclip is installed:

Users can copy password directly to clipboard

If not installed:

(Install 'pyperclip' for clipboard support)

🛠️ Technologies Used

Python 3.x

random

string

Optional: pyperclip (clipboard support)

▶️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/your-username/password-generator.git
cd password-generator

2️⃣ (Optional) Install Clipboard Support
pip install pyperclip

3️⃣ Run the Program
python PasswordGenerator.py

💻 Example Usage
=== Random Password Generator ===
Enter password length (4 - 128): 12
Include letters? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y
Enter characters to exclude (optional): 0O1l

Generated Password: g$7kP!x9T@aQ
Copy to clipboard? (y/n): y
Password copied to clipboard!

🧩 Code Architecture
main()
 ├── get_password_length()
 └── generate_password()
       ├── Character selection
       ├── Exclusion filtering
       ├── Strength enforcement
       └── Random shuffle

🔒 Security Note

This project uses Python’s built-in random module.

For production-level cryptographic security, consider replacing:

random.choice()


with:

secrets.choice()


from Python’s secrets module.

🔮 Future Improvements

🖥️ GUI version (Tkinter / PyQt)

🌐 Web-based version

🔐 Password strength meter

📁 Save generated passwords to encrypted file

🎨 Colored terminal output

📊 Entropy calculation display

🤝 Contributing

Pull requests are welcome.
For major changes, please open an issue first to discuss improvements.

📜 License

This project is licensed under the MIT License.

👨‍💻 Author

Keshav Marda
