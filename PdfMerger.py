import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfMerger


class PDFMergerApp:
    """A simple GUI application to merge multiple PDF files into one.

    Important steps are commented in each method.
    """

    def __init__(self, root):
        # Initialize main window
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("600x400")
        self.root.configure(bg="#f0f4f7")

        # Holds the selected PDF file paths
        self.pdf_files = []

        # Build UI
        self.create_widgets()

    def create_widgets(self):
        """Create and place the GUI widgets.

        - Title label
        - Listbox to show selected files
        - Buttons to add/remove/merge files
        """
        title_label = tk.Label(self.root, text="PDF Merger", font=("Arial", 20), bg="#f0f4f7", fg="#333")
        title_label.pack(pady=10)

        # Listbox shows the files user selected
        self.listbox = tk.Listbox(self.root, selectmode=tk.MULTIPLE, width=80, height=10, font=("Arial", 10))
        self.listbox.pack(pady=5)

        button_frame = tk.Frame(self.root, bg="#f0f4f7")
        button_frame.pack(pady=10)

        add_file_button = tk.Button(
            button_frame,
            text="Add Files",
            command=self.add_files,
            bg="#4caf50",
            fg="white",
            font=("Arial", 12),
            padx=10,
            pady=5,
        )
        add_file_button.pack(side="left", padx=5)

        remove_file_button = tk.Button(
            button_frame,
            text="Remove Selected",
            command=self.remove_files,
            bg="#f44336",
            fg="white",
            font=("Arial", 12),
            padx=10,
            pady=5,
        )
        remove_file_button.pack(side="left", padx=5)

        merge_file_button = tk.Button(
            button_frame,
            text="Merge Files",
            command=self.merge_files,
            bg="#2196f3",
            fg="white",
            font=("Arial", 12),
            padx=10,
            pady=5,
        )
        merge_file_button.pack(side="left", padx=5)

    def add_files(self):
        """Open a file dialog to add PDF files and display them in the listbox.

        - Uses `askopenfilenames` which can return multiple file paths.
        - Prevents duplicates by checking `self.pdf_files`.
        """
        files = filedialog.askopenfilenames(filetypes=[("PDF Files", "*.pdf")], title="Select PDF files")
        for file in files:
            if file not in self.pdf_files:
                self.pdf_files.append(file)
                self.listbox.insert(tk.END, file)

    def remove_files(self):
        """Remove selected files from the listbox and internal list.

        We remove indices in reverse order so popping doesn't shift remaining indices.
        """
        selected_indices = self.listbox.curselection()
        for index in reversed(selected_indices):
            self.pdf_files.pop(index)
            self.listbox.delete(index)

    def merge_files(self):
        """Merge the selected PDF files into a single PDF.

        - Requires at least two PDFs to proceed.
        - Opens a save dialog for destination path.
        - Uses PyPDF2.PdfMerger to append and write the output.
        """
        if len(self.pdf_files) < 2:
            messagebox.showwarning("No Files", "Please add at least two PDF files to merge.")
            return

        save_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")], title="Save Merged PDF As")
        if not save_path:
            return

        try:
            merger = PdfMerger()
            # Append each PDF file to the merger
            for pdf_file in self.pdf_files:
                merger.append(pdf_file)

            # Write merged content to the chosen file
            merger.write(save_path)
            merger.close()

            messagebox.showinfo("Success", f"Merged PDF saved to: {save_path}")
        except Exception as e:
            # Show any error that occurred during merging
            messagebox.showerror("Error", f"An error occurred while merging PDFs:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerApp(root)
    root.mainloop()