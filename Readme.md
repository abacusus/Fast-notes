# Fast Notes Scraper 📝⚡

A lightweight Python tool that quickly generates clean, structured notes by scraping Google’s AI Overview (or search summary) and exporting the content into a Jupyter Notebook (`.ipynb`). The notebook can then be easily converted into a polished PDF for studying, sharing, or archiving.

---

## 🚀 Features

* 🔍 Scrapes Google search overview content
* 📒 Automatically structures notes into a Jupyter Notebook
* 🧠 Designed for fast learning and revision
* 📄 Easy conversion from `.ipynb` → PDF
* ⚡ Minimal setup and quick execution

---

## 🏗️ How It Works

1. User provides a search query
2. Script fetches Google search results
3. Extracts the AI Overview / summary section
4. Cleans and formats the content
5. Writes structured notes into a `.ipynb` file
6. Notebook can be converted to PDF using Jupyter tools

---

## 📦 Requirements

Install dependencies before running:



```bash
pip install selenium
```

---

## ⚙️ Usage

Change the TOPICS inside the code 

Run the script :

```bash
python script.py 
```

### Output:

* `Result.ipynb`

---

## 📄 Convert Notebook to PDF

You can use the online tools to convert it such as [runcell.dev](https://www.runcell.dev/tool/jupyter-to-pdf)(works perfectly fine)



## ⚠️ Limitations

* AI Overview may not appear for all queries
* Risk of incomplete or truncated summaries
* Require  handling(for captcha)
* May contain Rubbish in-between topics (i'll fix that soon )

---

## 🧠 Example Workflow

1. Run script with topic
2. Open generated notebook
3. Add personal annotations if needed
4. Export to PDF
5. Use as revision notes

---

## 🔒 Disclaimer

This tool is for educational purposes only. Scraping Google content may violate their Terms of Service. Use responsibly.

---

## 💡 TO DO 



### 1. Better Notebook Formatting

### 2. Error Handling & Robustness

* Retry mechanisms
* CAPTCHA detection handling

### 3. Export Options

* Markdown (`.md`)
* Word (`.docx`)
* PDF (`.pdf`)

### 4. Topic Structuring

* Automatically split notes into sections:

  * Definitions
  * Key concepts
  * Examples

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first to discuss what you would like to improve.

---

## 📜 License

MIT License

---

## ✨ Summary

This project helps you go from **search → structured notes → PDF** in seconds, making it ideal for students(specially for last day learners).
