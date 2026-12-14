# Smart Calculator Web Application

A simple, beginner-friendly **Smart Calculator** built with **Python**, **Flask**, **HTML**, and **CSS** — with **no JavaScript** — designed as a college mini-project.

---

## Features

- **Basic Arithmetic**: Addition (`+`), Subtraction (`-`), Multiplication (`×`), Division (`÷`)
- **Percentage (`%`)**: Converts a number into its percentage value (e.g., `50%` = `0.5`, `200×10%` = `20`)
- **Decimal Support**: Handles floating-point calculations cleanly
- **Clear All (`AC`)**: Resets the current expression and result
- **Delete Last (`DEL`)**: Removes the last entered character
- **Error Handling**: Safely catches division by zero and invalid expressions
- **Safe Evaluation**: Uses a custom Python tokenizer and two-pass BODMAS/PEMDAS evaluator instead of `eval()`
- **Responsive Design**: Works smoothly on Android, iPhone, tablets, and desktop browsers

---

## Project Structure

```text
Smart-Calculator/
├── app.py                # Flask backend and safe expression evaluator
├── requirements.txt      # Python dependencies
├── vercel.json           # Vercel deployment configuration
├── .gitignore            # Git ignore rules
├── README.md             # Project documentation
├── static/
│   └── style.css         # Responsive modern CSS styling
└── templates/
    └── index.html        # HTML calculator interface (no JavaScript)
```

---

## How It Works (Viva Explanation)

1. **No JavaScript**: Every button inside `templates/index.html` is an HTML `<button type="submit">` inside a `<form method="POST">`. A hidden `<input>` keeps track of the current expression across requests.
2. **Backend Processing**: When a button is clicked, Flask receives the current `expression` and the clicked `btn` value in `app.py`.
3. **Safe Math Evaluation**:
   - `tokenize()` converts the string (like `12+3×4`) into numbers and operators while validating characters.
   - `evaluate_tokens()` applies operator precedence: first `×` and `÷` (checking for division by zero), then `+` and `-`.
   - `format_result()` removes unnecessary `.0` or floating-point rounding noise.

---

## Installation & Running Locally

### 1. Navigate to the project folder
```bash
cd Smart-Calculator
```

### 2. (Optional) Create and activate a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Flask application
```bash
python app.py
```

### 5. Open in your browser
Visit:
```text
http://127.0.0.1:5000
```

---

## Deploying to Vercel

This project includes `vercel.json` and `requirements.txt`, so it is ready to deploy on Vercel.

### Option 1: Using Vercel CLI
```bash
npm i -g vercel
cd Smart-Calculator
vercel
```
Follow the prompts, and Vercel will deploy your Flask app and give you a live URL.

### Option 2: Using GitHub + Vercel Dashboard
1. Push the `Smart-Calculator` folder to a GitHub repository.
2. Go to [vercel.com](https://vercel.com), click **Add New Project**, and import your repository.
3. Click **Deploy** (Vercel automatically detects `vercel.json` and `requirements.txt`).

